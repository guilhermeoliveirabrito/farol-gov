import logging
import random
import threading
import time
from collections import Counter, defaultdict, deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, as_completed, wait
from contextlib import contextmanager, nullcontext
from dataclasses import dataclass, field
from datetime import UTC, datetime

from .checks import ERROR, PASS, WARN, Resultado
from .checks import dns as checks_dns
from .checks import web as checks_web
from .dominios import Entidade, alternativo, coordenada, dominio_email, fora_do_gov_br
from .nota import METODOLOGIA, PESOS, calcular_nota, conceito

log = logging.getLogger(__name__)

# avisos sobre a qualidade do dado (nao sao falhas de seguranca)
NAO_RESOLVE = "nao_resolve"
ALTERNATIVO = "dominio_alternativo"
FORA_GOV_BR = "fora_do_gov_br"
COMPARTILHADO = "dominio_compartilhado"
INCOMPLETA = "verificacao_incompleta"

# com esses avisos o municipio fica fora do ranking ate alguem confirmar o dominio
TIRA_DO_RANKING = {FORA_GOV_BR, COMPARTILHADO}

CHECKS_DNS = ("dnssec", "caa", "spf", "dmarc", "email_tls")

# erros que valem uma segunda tentativa, com mais calma (timeout, servidor sobrecarregado)
ERROS_TRANSITORIOS = ("timeout", "outro", "LifetimeTimeout", "NoNameservers")


class LimitePorServidor:
    """Muitas prefeituras ficam no mesmo servidor (empresa de hospedagem, datacenter do estado).

    Sem limite, 32 threads batiam no mesmo IP ao mesmo tempo, o servidor passava a
    recusar ou demorar e a prefeitura levava timeout. Aqui cada IP aceita poucas
    verificacoes simultaneas.
    """

    def __init__(self, por_ip=3):
        self.por_ip = por_ip
        self._trava = threading.Lock()
        self._sem = defaultdict(lambda: threading.Semaphore(self.por_ip))

    @contextmanager
    def __call__(self, ip):
        with self._trava:
            sem = self._sem[ip]
        with sem:
            yield


@dataclass
class Preparo:
    """Tudo que depende so de DNS. Sai antes da parte web pra gente saber o IP de cada
    site e conseguir distribuir as visitas sem empilhar threads no mesmo servidor."""

    entidade: Entidade
    host: str
    existe: bool
    ips: list
    avisos: list
    dns: list = field(default_factory=list)
    # www.<host> quando o host e o dominio "pelado" e o www tambem existe: muita
    # prefeitura tem o site so no www (guarulhos.sp.gov.br nao responde, o www sim)
    reserva: str = ""

    @property
    def servidor(self):
        """Chave da fila de visitas: o IP, ou o proprio host se o DNS nao deu IP."""
        if not self.existe:
            return None
        return self.ips[0] if self.ips else self.host


def preparar(entidade, resolver):
    host = entidade.dominio
    avisos = []

    existe, dnssec, ips = checks_dns.checar_dnssec(host, resolver)
    if not existe:
        alt = alternativo(host)
        existe_alt, dnssec_alt, ips_alt = checks_dns.checar_dnssec(alt, resolver)
        if existe_alt:
            host, existe, dnssec, ips = alt, True, dnssec_alt, ips_alt
            avisos.append(ALTERNATIVO)
        else:
            avisos.append(NAO_RESOLVE)

    reserva = ""
    if existe and not host.startswith("www."):
        try:
            if resolver.endereco("www." + host)[0]:
                reserva = "www." + host
        except checks_dns.ErroDNS:
            pass

    # dominio fora do .gov.br conferido a mao (data/correcoes.csv) e da prefeitura sim
    if fora_do_gov_br(host) and getattr(entidade, "origem", "") != "manual":
        avisos.append(FORA_GOV_BR)

    email = dominio_email(host)
    if existe and ips:
        infra = checks_dns.infra_dns(host, email, resolver)
        if infra:
            dnssec = Resultado("dnssec", dnssec.status, f"{dnssec.detalhe}; {infra}")
    if existe and not ips and dnssec.status == ERROR and dnssec.detalhe.startswith(ERROS_TRANSITORIOS):
        # o DNS do dominio nem respondeu o endereco; as outras consultas vao pro mesmo
        # servidor e so iam gastar mais 1 minuto de timeouts. a repescagem tenta de novo
        dns = [dnssec, *(Resultado(nome, ERROR, dnssec.detalhe) for nome in CHECKS_DNS if nome != "dnssec")]
    else:
        dns = [
            dnssec,
            checks_dns.checar_caa(email, resolver, zona_responde=existe and bool(ips)),
            _com_dkim(checks_dns.checar_spf(email, resolver), email, resolver),
            checks_dns.checar_dmarc(email, resolver),
            checks_dns.checar_email_tls(email, resolver),
        ]
    return Preparo(entidade, host, existe, list(ips or []), avisos, dns, reserva)


def _com_dkim(spf, email, resolver):
    """DKIM e a conta de consultas do SPF vao de carona no detalhe do SPF (tudo diz quem
    pode mandar e-mail pela prefeitura). Nao muda o status do SPF: so vira detalhe."""
    detalhe = spf.detalhe
    if spf.status in (PASS, WARN):
        n = checks_dns.consultas_spf(email, resolver)
        detalhe += f"; passa de {checks_dns.LIMITE_SPF} consultas DNS (invalido)" if n > checks_dns.LIMITE_SPF else f"; {n} consulta(s) DNS"
    seletor = checks_dns.achar_dkim(email, resolver)
    if seletor:
        detalhe += f"; DKIM no seletor {seletor}"
    return Resultado("spf", spf.status, detalhe)


def visitar(prep, cliente):
    """Parte web. Devolve (acessivel, resultados)."""
    if not prep.existe:
        return False, [Resultado(nome, ERROR, "dominio nao resolve") for nome in PESOS if nome not in CHECKS_DNS]
    acessivel, web = checks_web.checar_web(prep.host, cliente)
    if not acessivel and prep.reserva:
        acessivel_www, web_www = checks_web.checar_web(prep.reserva, cliente)
        if acessivel_www:
            prep.host = prep.reserva
            if ALTERNATIVO not in prep.avisos:
                prep.avisos.append(ALTERNATIVO)
            return acessivel_www, web_www
    return acessivel, web


def sem_tempo(prep):
    """Quando o prazo da varredura acaba antes de visitar o site: fica sem nota nesta rodada."""
    return com_erro(prep, "prazo: a varredura acabou antes de chegar neste site")


def sem_dns(entidade, motivo="prazo: a varredura acabou antes de chegar neste site"):
    """Preparo de quem nem chegou a ter o DNS consultado."""
    dns = [Resultado(nome, ERROR, motivo) for nome in CHECKS_DNS]
    return Preparo(entidade, entidade.dominio, True, [], [], dns)


def com_erro(prep, motivo):
    return True, [Resultado(nome, ERROR, motivo) for nome in PESOS if nome not in CHECKS_DNS]


def montar(prep, acessivel, web):
    ent = prep.entidade
    avisos = list(prep.avisos)
    resultados = prep.dns + web
    nota = calcular_nota(resultados) if acessivel else None
    if acessivel and nota is None:
        avisos.append(INCOMPLETA)

    por_nome = {r.check: r for r in resultados}
    return {
        "ibge": ent.ibge,
        "municipio": ent.municipio,
        "uf": ent.uf,
        "lat": coordenada(ent.lat),
        "lon": coordenada(ent.lon),
        "dominio": prep.host,
        "dominio_wikidata": ent.dominio,
        "ip": prep.ips[0] if prep.ips else None,
        "acessivel": acessivel,
        "ranking": nota is not None and not TIRA_DO_RANKING.intersection(avisos),
        "nota": nota,
        "conceito": conceito(nota) if nota is not None else None,
        "avisos": avisos,
        # sempre na ordem dos PESOS, que e a ordem da pagina
        "checks": {n: {"status": por_nome[n].status, "detalhe": por_nome[n].detalhe} for n in PESOS if n in por_nome},
    }


def avaliar(entidade, resolver, cliente, limite=None):
    prep = preparar(entidade, resolver)
    with limite(prep.servidor) if (limite and prep.servidor) else nullcontext():
        acessivel, web = visitar(prep, cliente)
    return montar(prep, acessivel, web)


def erros_transitorios(resultado):
    return sum(
        1 for c in resultado["checks"].values()
        if c["status"] == ERROR and c["detalhe"].startswith(ERROS_TRANSITORIOS)
    )


def marcar_compartilhados(resultados):
    """Mesmo dominio pra mais de um municipio quase sempre e erro no cadastro (site de associacao etc)."""
    contagem = Counter(r["dominio"] for r in resultados)
    for r in resultados:
        if contagem[r["dominio"]] > 1 and COMPARTILHADO not in r["avisos"]:
            r["avisos"].append(COMPARTILHADO)
            r["ranking"] = False


# depois de tantas visitas seguidas sem resposta nenhuma, o servidor so recebe uma
# sondagem rapida antes de cada visita completa (muito provedor bloqueia IP de fora do
# Brasil, e cada site desses levava um minuto inteiro de timeouts)
FALHAS_PARA_SONDAR = 3


def _rodar(entidades, resolver_factory, cliente, workers, por_ip, progresso=None, prazo=None, sondagem=None):
    """Avalia todo mundo e devolve (resultados, ibges que ficaram sem visita por prazo).

    Duas filas andando ao mesmo tempo:
    - DNS de cada cidade (rapido na maioria, mas tem zona que demora muito pra responder)
    - visita ao site, que entra assim que o DNS daquela cidade sai, numa fila por
      servidor: no maximo `por_ip` visitas ao mesmo IP, e a proxima so entra quando
      uma termina, entao nenhuma thread fica parada esperando a vez de um servidor.

    Antes cada thread esperava num semaforo a vez do IP dela, e um provedor lento com
    centenas de prefeituras prendia as 32 threads. Depois o DNS virou uma fase separada,
    mas sozinha ela levou 40 min na varredura de 17/11 e a parte web ficou sem tempo.

    Com `prazo` (segundos), quem nao foi visitado a tempo sai sem nota nesta rodada.
    Com `sondagem` (um cliente com timeout curto), servidor que nao respondeu as
    primeiras visitas passa a ser sondado antes; se a sondagem responder, a visita
    completa acontece normalmente.
    """
    fim = time.monotonic() + prazo if prazo is not None else None
    total = len(entidades)
    resultados = {}

    def restante():
        return None if fim is None else max(0.0, fim - time.monotonic())

    def guardar(ibge, resultado):
        resultados[ibge] = resultado
        if progresso:
            progresso(len(resultados), total)

    # servidor -> [visitas seguidas sem resposta, ja respondeu alguma vez]
    estado = defaultdict(lambda: [0, False])
    filas = defaultdict(deque)
    em_voo = Counter()

    def visita(prep, sondar):
        inicio = time.monotonic()
        acessivel, web = visitar(prep, sondagem) if sondar else (False, None)
        if not sondar or acessivel:
            acessivel, web = visitar(prep, cliente)
        gasto = time.monotonic() - inicio
        if gasto > 90:
            log.warning("lento: %s (%s) levou %.0fs", prep.host, prep.servidor, gasto)
        return montar(prep, acessivel, web)

    # dnspython nao garante ser thread-safe, entao cada consulta cria o seu resolver.
    # mesmas 32 threads: com 64 os resolvers publicos comecaram a deixar consulta sem resposta
    # dns fica em no maximo 32 threads pra nao estourar o limite dos resolvers publicos
    # (eles so sao usados primeiro na consulta do endereco). as visitas podem ter mais,
    # porque cada servidor ja tem o seu limite (por_ip) e quase todo o tempo e espera de rede
    pool_dns = ThreadPoolExecutor(max_workers=min(workers, 32))
    pool_web = ThreadPoolExecutor(max_workers=workers)
    pendentes = {pool_dns.submit(preparar, e, resolver_factory()): ("dns", e) for e in entidades}

    def mandar(servidor):
        prep = filas[servidor].popleft()
        falhas, ja_respondeu = estado[servidor]
        sondar = sondagem is not None and not ja_respondeu and falhas >= FALHAS_PARA_SONDAR
        em_voo[servidor] += 1
        pendentes[pool_web.submit(visita, prep, sondar)] = ("web", prep)

    try:
        while pendentes:
            prontos, _ = wait(pendentes, timeout=restante(), return_when=FIRST_COMPLETED)
            if not prontos:
                break  # prazo acabou
            for fut in prontos:
                tipo, item = pendentes.pop(fut)
                if tipo == "dns":
                    try:
                        prep = fut.result()
                    except Exception:
                        log.exception("erro inesperado no dns de %s", item.dominio)
                        guardar(item.ibge, montar(sem_dns(item), *com_erro(None, "erro inesperado na verificacao")))
                        continue
                    if prep.servidor is None:
                        # nem resolveu: nao tem site pra visitar
                        guardar(item.ibge, montar(prep, *visitar(prep, cliente)))
                    else:
                        filas[prep.servidor].append(prep)
                        if em_voo[prep.servidor] < por_ip:
                            mandar(prep.servidor)
                    continue

                prep = item
                em_voo[prep.servidor] -= 1
                try:
                    resultado = fut.result()
                    marca = estado[prep.servidor]
                    if resultado["acessivel"]:
                        marca[:] = [0, True]
                    else:
                        marca[0] += 1
                except Exception:
                    log.exception("erro inesperado em %s", prep.host)
                    resultado = montar(prep, *com_erro(prep, "erro inesperado na verificacao"))
                guardar(prep.entidade.ibge, resultado)
                if filas[prep.servidor]:
                    mandar(prep.servidor)
    finally:
        espera = fim is None
        pool_dns.shutdown(wait=espera, cancel_futures=True)
        pool_web.shutdown(wait=espera, cancel_futures=True)

    # o que nao deu tempo. quem ja tinha dns fica com ele; o resto nem isso
    sem_prazo = set()
    for tipo, item in pendentes.values():
        prep = item if tipo == "web" else sem_dns(item)
        resultados[prep.entidade.ibge] = montar(prep, *sem_tempo(prep))
        sem_prazo.add(prep.entidade.ibge)
    for fila in filas.values():
        for prep in fila:
            resultados[prep.entidade.ibge] = montar(prep, *sem_tempo(prep))
            sem_prazo.add(prep.entidade.ibge)
    if sem_prazo:
        log.warning("prazo de %ss acabou: %d sites ficaram sem visita", prazo, len(sem_prazo))
    return resultados, sem_prazo


def _repescar_dns(entidades, resultados, resolver_factory, workers, prazo):
    """Refaz so o DNS e junta com a parte web que ja tinha dado certo. Devolve quantos melhoraram."""
    melhoraram = 0
    pool = ThreadPoolExecutor(max_workers=workers)
    futuros = {pool.submit(preparar, e, resolver_factory()): e for e in entidades}
    try:
        for fut in as_completed(futuros, timeout=prazo):
            ent = futuros[fut]
            antigo = resultados[ent.ibge]
            try:
                prep = fut.result()
            except Exception:
                log.exception("erro inesperado na repescagem do dns de %s", ent.dominio)
                continue
            if prep.host != antigo["dominio"]:
                continue  # resolveu outro host (www ou sem www); melhor nao misturar
            web = [Resultado(n, c["status"], c["detalhe"]) for n, c in antigo["checks"].items() if n not in CHECKS_DNS]
            novo = montar(prep, antigo["acessivel"], web)
            if erros_transitorios(novo) < erros_transitorios(antigo):
                resultados[ent.ibge] = novo
                melhoraram += 1
    except TimeoutError:
        log.warning("prazo da repescagem do dns acabou")
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    return melhoraram


def varrer(entidades, resolver_factory, cliente, workers=32, progresso=None, cliente_lento=None, por_ip=3, prazo=90 * 60, prazo_repescagem=1200, sondagem=None):
    """Roda avaliar() em paralelo, com uma repescagem no fim pra quem deu timeout.

    resolver_factory cria um resolver por tarefa. cliente_lento (timeout maior) e usado
    so na repescagem; se nao vier, a repescagem usa o mesmo cliente. As duas passadas
    tem prazo pra caber com folga no job do Actions (na de 17/11 a repescagem sozinha
    passou de 50 minutos e a varredura nao terminou).
    """
    # embaralha com semente fixa: a lista vem por codigo IBGE, o que junta cidades do mesmo
    # estado (e muitas vezes do mesmo servidor) uma atras da outra
    ordem = list(entidades)
    random.Random(0).shuffle(ordem)

    resultados, sem_prazo = _rodar(ordem, resolver_factory, cliente, workers, por_ip, progresso, prazo=prazo, sondagem=sondagem)

    # repescagem em duas partes:
    # - so DNS: o site respondeu, mas alguma consulta DNS estourou o tempo. Refaz so o DNS,
    #   que e rapido, e junta com a visita que ja foi feita
    # - visita: deu timeout no site. Refaz tudo com mais paciencia
    # quem ficou sem visita por prazo nao entra (o erro dele nao e transitorio)
    so_dns, visita = [], []
    for e in ordem:
        r = resultados.get(e.ibge)
        if r is None or not erros_transitorios(r):
            continue
        web_ok = not any(
            c["status"] == ERROR and c["detalhe"].startswith(ERROS_TRANSITORIOS)
            for nome, c in r["checks"].items() if nome not in CHECKS_DNS
        )
        (so_dns if web_ok and r["acessivel"] else visita).append(e)

    repescados = 0
    sem_resposta = 0
    fim_repescagem = time.monotonic() + prazo_repescagem
    if so_dns:
        log.warning("repescagem do dns: %d dominios", len(so_dns))
        repescados += _repescar_dns(so_dns, resultados, resolver_factory, workers, prazo_repescagem / 2)
    if visita:
        log.warning("repescagem: %d dominios com timeout, tentando de novo com mais calma", len(visita))
        # 2 por IP: com 1 so, um servidor com centenas de prefeituras virava fila de horas
        restante = max(0.0, fim_repescagem - time.monotonic())
        segunda, nao_visitados = _rodar(visita, resolver_factory, cliente_lento or cliente, max(2, workers // 2), 2, prazo=restante)
        sem_resposta = len(nao_visitados)
        for ibge, novo in segunda.items():
            # quem ficou sem visita na repescagem mantem o resultado da primeira passada
            if ibge not in nao_visitados and erros_transitorios(novo) < erros_transitorios(resultados[ibge]):
                resultados[ibge] = novo
                repescados += 1
    pendentes = so_dns + visita

    lista = sorted(resultados.values(), key=lambda r: r["ibge"])
    marcar_compartilhados(lista)
    return {
        "gerado_em": datetime.now(UTC).isoformat(timespec="seconds"),
        "metodologia": METODOLOGIA,
        "total": len(lista),
        "sem_visita_por_prazo": len(sem_prazo),
        "repescagem": {"tentados": len(pendentes), "recuperados": repescados, "fora_do_prazo": sem_resposta},
        "resultados": lista,
    }
