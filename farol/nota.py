import re
import zlib

from .checks import ERROR, PASS, WARN

# versao da metodologia; muda quando entra/sai item ou peso, pra nao comparar nota de regras diferentes
# 5: a nota base volta a ser a da metodologia 2 (cumpre = 100% do item, parcial = 50%)
#    e os detalhes viram pontos pequenos somados por cima, que desempatam (DETALHES)
METODOLOGIA = 5

# ver docs/metodologia.md antes de mexer nisso. A ordem aqui e a ordem que aparece na pagina.
PESOS = {
    "https": 3,
    "redirect": 2,
    "tls": 2,
    "tls_antigo": 1,
    "hsts": 1,
    "headers": 1,
    "conteudo_misto": 1,
    "cookies": 1,
    "security_txt": 1,
    # os dois abaixo sao verificados e aparecem na pagina, mas nao entram na nota base:
    # valem como detalhe (ver DETALHES)
    "versao_exposta": 0,
    "dnssec": 2,
    "caa": 1,
    "spf": 1,
    "dmarc": 3,
    "email_tls": 0,
    # LGPD na pagina inicial (rastreador, politica de privacidade, encarregado): so detalhe
    "privacidade": 0,
}

VALORES = {PASS: 1.0, WARN: 0.5}

FAIXAS = [(90, "A"), (75, "B"), (55, "C"), (35, "D")]

# precisa ter verificado pelo menos 70% do peso pra ganhar nota
COBERTURA_MINIMA = 0.7


def grau(check, status, detalhe=""):
    """Quanto do item conta na nota base: cumpre 1, parcial 0,5, o resto 0.

    Na metodologia 3 e 4 o item cumprido perdia um pouco quando parava no minimo (TLS 1.2,
    DMARC quarantine...). Isso derrubou a nota de todo mundo. Esses detalhes agora somam
    pontos por cima da nota base (DETALHES), em vez de descontar dela.
    """
    return VALORES.get(status, 0.0)


def calcular_nota(resultados, graus=None):
    """Nota de 0 a 100 considerando so os itens que deu pra verificar.

    graus: {check: 0..1} ja calculado (vem do historico); sem ele, sai de grau().

    Item com `error` (timeout nosso, DNS que nao respondeu) sai da conta em vez de
    valer zero: a prefeitura nao deve perder ponto por uma falha da varredura.
    Se faltar verificacao demais, devolve None.
    """
    avaliados = [r for r in resultados if r.check in PESOS]
    verificados = [r for r in avaliados if r.status != ERROR]
    # a cobertura e medida sobre os itens que existiam na varredura (semanas antigas tinham menos)
    peso_total = sum(PESOS[r.check] for r in avaliados)
    peso_verificado = sum(PESOS[r.check] for r in verificados)
    if not peso_verificado or peso_verificado < COBERTURA_MINIMA * peso_total:
        return None
    def valor(r):
        if graus is not None and r.check in graus:
            return graus[r.check]
        return grau(r.check, r.status, r.detalhe)

    pontos = sum(PESOS[r.check] * valor(r) for r in verificados)
    return round(100 * pontos / peso_verificado, 1)


def conceito(nota):
    for minimo, letra in FAIXAS:
        if nota >= minimo:
            return letra
    return "F"


# detalhes: cada um soma poucos pontos (1, 0,5, 0,25 ou 0,1) por cima da nota base.
# A nota base mede o essencial e vale muito mais (cada item essencial vale 5 pontos ou
# mais); os detalhes sao o passo alem do minimo e servem pra separar quem fez o
# essencial igual. (chave, texto, pontos)
# (chave, texto, pontos maximos), do mais importante pro menos. Cada detalhe vale um
# tanto diferente (nada de varios valendo 0,5): com valores repetidos, configuracoes
# diferentes caiam no mesmo total por coincidencia. Alguns sao graduais e dao so parte.
DETALHES = (
    ("dmarc_reject", "DMARC bloqueando e-mail falso: reject vale tudo, quarantine 40%, proporcional ao pct", 1.20),
    ("csp", "Content-Security-Policy na página", 1.10),
    ("versao_oculta", "Não mostra a versão do servidor nem do sistema do site", 0.95),
    ("tls13", "TLS 1.3", 0.90),
    ("jquery_atual", "jQuery atual: tudo a partir do 3.5 (antes tem XSS conhecido), 60% no 3.0 a 3.4, 20% no 2.x", 0.85),
    ("mta_sts", "MTA-STS: exige criptografia no e-mail enviado para a prefeitura", 0.80),
    ("dkim", "DKIM: o e-mail sai assinado (procurado nos seletores mais comuns)", 0.75),
    ("scripts_de_fora", "Poucos scripts de outros sites: cada site de fora tira um quinto", 0.70),
    ("bibliotecas_sem_falha", "Sem jQuery UI, Bootstrap ou AngularJS em versão com falha conhecida: cada uma tira metade", 0.68),
    ("sem_rastreadores", "Sem rastreadores de terceiros (Google Analytics, pixel do Facebook...): cada um tira 30%", 0.65),
    ("spf_hardfail", "SPF terminando em -all: recusa quem não está na lista", 0.60),
    ("hsts_subdominios", "HSTS cobrindo os subdomínios", 0.55),
    ("csp_estrita", "CSP sem unsafe-inline nem unsafe-eval", 0.50),
    ("politica_privacidade", "Link para a política de privacidade / LGPD na página inicial", 0.48),
    ("sri", "Scripts de fora com SRI: o navegador recusa se alguém trocar o arquivo", 0.45),
    ("hsts_preload", "HSTS pronto para a lista de preload dos navegadores", 0.42),
    ("referrer_policy", "Referrer-Policy: não vaza o endereço da página para outros sites", 0.40),
    ("caa_proprio", "CAA no próprio domínio, sem depender do registro do estado", 0.38),
    ("dmarc_relatorios", "DMARC mandando relatórios (rua=)", 0.36),
    ("permissions_policy", "Permissions-Policy: desliga câmera, microfone e afins que o site não usa", 0.34),
    ("tls_rpt", "TLS-RPT: recebe relatório quando o e-mail chega sem criptografia", 0.32),
    ("spf_no_limite", "SPF dentro do limite de 10 consultas DNS (passou disso, quem recebe ignora o SPF)", 0.29),
    ("cookies_samesite", "Cookies com SameSite (ou nenhum cookie na página inicial), proporcional à parte que tem", 0.30),
    ("encarregado", "Encarregado de dados (LGPD) indicado na página inicial", 0.28),
    ("sem_midia_http", "Nenhuma imagem ou vídeo por http://: cada arquivo tira 10%", 0.26),
    ("links_internos_https", "Links para a própria prefeitura já com https://: cada um por http tira 10%", 0.23),
    ("hsts_idade", "HSTS longo: proporcional ao max-age, cheio a partir de 2 anos", 0.24),
    ("coop", "Cross-Origin-Opener-Policy: isola a página de janelas abertas por outros sites", 0.22),
    ("cert_automatico", "Certificado de até 100 dias (renovação automática)", 0.21),
    ("iframes_de_fora", "Poucos sites de fora embutidos (vídeo, rede social, mapa): cada um tira 20%", 0.20),
    ("estilos_de_fora", "CSS e fontes servidos pela própria prefeitura (Google Fonts recebe o IP de quem visita): cada site de fora tira 20%", 0.19),
    ("cookies_na_entrada", "Poucos cookies gravados só de abrir a página inicial: cada um tira 20%", 0.18),
    ("dns_dois_provedores", "Servidores DNS em pelo menos dois provedores", 0.17),
    ("ipv6", "Site com IPv6", 0.16),
    ("nome_oculto", "Não mostra nem o nome do software do servidor", 0.15),
    ("security_txt_expires", "security.txt com validade (Expires)", 0.14),
    ("redirect_permanente", "Redirecionamento para HTTPS permanente (301/308): o navegador nem tenta mais o HTTP", 0.13),
    ("cert_com_e_sem_www", "Certificado vale com e sem www", 0.12),
    ("corp", "Cross-Origin-Resource-Policy: outro site não embute os arquivos da prefeitura", 0.11),
    ("dmarc_estrito", "DMARC com alinhamento estrito (adkim=s ou aspf=s)", 0.10),
    ("coep", "Cross-Origin-Embedder-Policy", 0.09),
    ("dns_redundante", "Mais de dois servidores DNS: metade com três, tudo com quatro ou mais", 0.08),
    ("caa_sem_curinga", "CAA proíbe certificado curinga (*.dominio)", 0.07),
    ("caa_iodef", "CAA com iodef: avisa a prefeitura se alguém pedir certificado indevido", 0.06),
)
PONTOS_DETALHE = {chave: pontos for chave, _, pontos in DETALHES}
# "versao" da tabela de detalhes: muda quando entra detalhe ou muda valor. O historico
# guarda, pra so comparar pontos de detalhe entre varreduras com a mesma tabela
VERSAO_DETALHES = zlib.crc32(repr(sorted(PONTOS_DETALHE.items())).encode()) & 0xFFFF
DOIS_ANOS = 2 * 365 * 86400


def detalhes_obtidos(checks):
    """checks: {nome: {"status", "detalhe"}} como no json da varredura.

    Devolve {chave: pontos} so dos detalhes que deram algum ponto, na ordem de DETALHES."""

    def cumpre(nome, *status):
        c = checks.get(nome) or {}
        return str(c.get("detalhe", "")) if c.get("status") in (status or ("pass",)) else None

    obtido = {}

    def ganha(chave, fracao=1.0):
        if fracao > 0:
            obtido[chave] = round(PONTOS_DETALHE[chave] * min(fracao, 1.0), 2)

    tls, hsts, headers = cumpre("tls"), cumpre("hsts"), cumpre("headers")
    dmarc, spf, caa = cumpre("dmarc"), cumpre("spf"), cumpre("caa")
    cookies, sec, versao, email = cumpre("cookies"), cumpre("security_txt"), cumpre("versao_exposta"), cumpre("email_tls")
    if tls == "TLSv1.3":
        ganha("tls13")
    if hsts is not None:
        h = hsts.lower()
        if "includesubdomains" in h:
            ganha("hsts_subdominios")
        if "preload" in h:
            ganha("hsts_preload")
        idade = re.match(r"max-age=(\d+)", h)
        if idade:
            ganha("hsts_idade", int(idade.group(1)) / DOIS_ANOS)
    if headers is not None:
        for chave, texto in (
            ("csp", "CSP"), ("csp_estrita", "CSP estrita"), ("referrer_policy", "Referrer-Policy"),
            ("permissions_policy", "Permissions-Policy"), ("coop", "COOP"), ("corp", "CORP"), ("coep", "COEP"),
        ):
            if re.search(rf"(?:com |, ){re.escape(texto)}(?:,|$)", headers):
                ganha(chave)
    misto = cumpre("conteudo_misto", "pass", "warn")
    if misto is not None:
        m = re.match(r"(\d+) imagem", misto)
        # cada imagem/video por http tira 0,025; 10 ou mais zera
        ganha("sem_midia_http", 1 - (int(m.group(1)) / 10 if m else 0))
        if "nenhum script de fora" in misto:
            ganha("scripts_de_fora")
        m = re.search(r"scripts de (\d+) site", misto)
        if m:
            # cada site de fora tira 0,15 dos 0,75
            ganha("scripts_de_fora", 1 - int(m.group(1)) / 5)
        m = re.search(r"com falha conhecida: ([^;]+)", misto)
        ganha("bibliotecas_sem_falha", 1 - 0.5 * len(m.group(1).split(", ")) if m else 1)
        m = re.search(r"(\d+) link\(s\) interno", misto)
        ganha("links_internos_https", 1 - (int(m.group(1)) / 10 if m else 0))
        if "todos com SRI" in misto:
            ganha("sri")
        jq = re.search(r"jQuery ([\d.]+|sem versao)", misto)
        if jq is None:
            ganha("jquery_atual")  # nem carrega jquery
        elif jq.group(1) != "sem versao":
            versao_jq = tuple(int(x) for x in jq.group(1).split(".") if x)
            if versao_jq >= (3, 5):
                ganha("jquery_atual")
            elif versao_jq >= (3,):
                ganha("jquery_atual", 0.6)
            elif versao_jq >= (2,):
                ganha("jquery_atual", 0.2)
    https = cumpre("https", "pass", "warn")
    if https is not None:
        m = re.search(r"certificado de (\d+) dias", https)
        if m and int(m.group(1)) <= 100:
            ganha("cert_automatico")
        if "vale com e sem www" in https:
            ganha("cert_com_e_sem_www")
    redirect = cumpre("redirect")
    if redirect is not None and "(permanente" in redirect:
        ganha("redirect_permanente")
    dns = str((checks.get("dnssec") or {}).get("detalhe", ""))
    if "IPv6" in dns:
        ganha("ipv6")
    m = re.search(r"em (\d+) provedor", dns)
    if m and int(m.group(1)) >= 2:
        ganha("dns_dois_provedores")
    m = re.search(r"(\d+) servidores DNS", dns)
    if m and int(m.group(1)) > 2:
        ganha("dns_redundante", (int(m.group(1)) - 2) / 2)
    if dmarc is not None:
        # reject recusa o e-mail falso; quarantine manda pro spam (vale menos); pct aplica so numa parte
        m = re.search(r"pct=(\d+)", dmarc)
        pct = int(m.group(1)) / 100 if m else 1
        if dmarc.startswith("p=reject"):
            ganha("dmarc_reject", pct)
        elif dmarc.startswith("p=quarantine"):
            ganha("dmarc_reject", 0.4 * pct)
        if "com relatorios" in dmarc:
            ganha("dmarc_relatorios")
        if "alinhamento estrito" in dmarc:
            ganha("dmarc_estrito")
    if spf is not None and re.search(r"(?:^|: )-all\b", spf):
        ganha("spf_hardfail")
    spf_qualquer = cumpre("spf", "pass", "warn")
    if spf_qualquer is not None and "consulta(s) DNS" in spf_qualquer:
        ganha("spf_no_limite")
    # DKIM vem no detalhe do SPF, qualquer que seja o status dele
    if "DKIM no seletor" in str((checks.get("spf") or {}).get("detalhe", "")):
        ganha("dkim")
    if caa is not None:
        if "herdado" not in caa:
            ganha("caa_proprio")
        if "iodef" in caa:
            ganha("caa_iodef")
        if "sem curinga" in caa:
            ganha("caa_sem_curinga")
    if cookies is not None:
        m = re.match(r"(\d+) cookie", cookies)
        sem = re.search(r"(\d+) sem SameSite", cookies)
        total = int(m.group(1)) if m else 0
        ganha("cookies_samesite", 1 - (int(sem.group(1)) / total if sem and total else 0))
    # cookie gravado so de abrir a pagina, antes de qualquer aceite (LGPD). conta pelo
    # total, inclusive os que falham no item cookies
    c = checks.get("cookies") or {}
    if c.get("status") in ("pass", "warn", "fail"):
        d = str(c.get("detalhe", ""))
        m = re.search(r"de (\d+) cookie", d) or re.match(r"(\d+) cookie", d)
        ganha("cookies_na_entrada", 1 - (int(m.group(1)) / 5 if m else 0))
    if sec is not None and "e Expires" in sec:
        ganha("security_txt_expires")
    if versao is not None:
        ganha("versao_oculta")
        if versao == "nao mostra o software":
            ganha("nome_oculto")
    if email is not None:
        ganha("mta_sts")
        if "e TLS-RPT" in email:
            ganha("tls_rpt")
    elif (checks.get("email_tls") or {}).get("status") == "warn":
        ganha("tls_rpt")
    priv = (checks.get("privacidade") or {})
    if priv.get("status") in ("pass", "warn", "fail"):
        d = str(priv.get("detalhe", ""))
        if "sem rastreadores" in d:
            ganha("sem_rastreadores")
        m = re.search(r"rastreadores: ([^;]+)", d)
        if m:
            ganha("sem_rastreadores", 1 - 0.3 * len(m.group(1).split(", ")))
        if "estilo e fonte da propria prefeitura" in d:
            ganha("estilos_de_fora")
        m = re.search(r"estilo/fonte de (\d+) site", d)
        if m:
            ganha("estilos_de_fora", 1 - 0.2 * int(m.group(1)))
        if "nada de fora embutido" in d:
            ganha("iframes_de_fora")
        m = re.search(r"(\d+) site\(s\) de fora embutido", d)
        if m:
            ganha("iframes_de_fora", 1 - 0.2 * int(m.group(1)))
        if "com link de privacidade" in d:
            ganha("politica_privacidade")
        if "encarregado indicado" in d:
            ganha("encarregado")
    return {chave: obtido[chave] for chave, _, _ in DETALHES if chave in obtido}


def detalhes_feitos(checks):
    """So as chaves dos detalhes que deram algum ponto."""
    return list(detalhes_obtidos(checks))


def pontos_de_detalhe(checks):
    return round(sum(detalhes_obtidos(checks).values()), 2)
