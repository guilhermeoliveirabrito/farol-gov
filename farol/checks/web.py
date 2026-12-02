"""Checks web: HTTPS, redirecionamento, TLS, HSTS, headers, conteúdo misto, cookies e security.txt.

Usa só a biblioteca padrão. Tudo aqui é GET simples, igual um navegador faria.
A única exceção é o teste de TLS antigo, que é só um handshake (sem requisição HTTP),
o mesmo que ferramentas como o SSL Labs fazem.
"""
import http.client
import re
import socket
import ssl
import time
import warnings
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlsplit

from farol import USER_AGENT

from . import ERROR, FAIL, PASS, WARN, Resultado

REDIRECTS = (301, 302, 303, 307, 308)
TLS_OK = ("TLSv1.2", "TLSv1.3")
HSTS_MINIMO = 31536000  # 1 ano
CERT_DIAS_AVISO = 14
CORPO_MAXIMO = 512 * 1024  # o suficiente pra achar recurso http:// no HTML da pagina inicial


@dataclass
class Resposta:
    url: str
    status: int
    headers: dict = field(default_factory=dict)
    corpo: bytes = b""
    tls: str | None = None
    # Set-Cookie fica separado: juntar com virgula quebra a data do Expires
    cookies: list = field(default_factory=list)
    # validade do certificado (epoch), so quando a conexao foi verificada
    expira: float | None = None
    # quando o certificado foi emitido (epoch): certificado curto = renovacao automatica
    emitido: float | None = None
    # nomes do certificado (subjectAltName), pra ver se cobre com e sem www
    nomes: tuple = ()


class ErroConexao(Exception):
    # tipo: certificado, tls, recusada, dns, timeout, outro
    def __init__(self, tipo, msg=""):
        super().__init__(f"{tipo}: {msg}" if msg else tipo)
        self.tipo = tipo
        self.msg = msg


def _contexto(verificar):
    ctx = ssl.create_default_context()
    if not verificar:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    return ctx


def _ler_com_prazo(resp, maximo, prazo):
    """Le ate `maximo` bytes, mas para no prazo. O timeout do socket vale por leitura,
    entao um servidor que manda poucos bytes por vez segurava a thread por minutos."""
    blocos, falta = [], maximo
    while falta > 0 and time.monotonic() < prazo:
        bloco = resp.read1(min(65536, falta))
        if not bloco:
            break
        blocos.append(bloco)
        falta -= len(bloco)
    return b"".join(blocos)


class ClienteHTTP:
    def __init__(self, timeout=10.0, tentativas=2):
        self.timeout = timeout
        self.tentativas = tentativas

    def get(self, url, verificar=True, ler=0):
        erro = None
        for _ in range(self.tentativas):
            try:
                return self._get(url, verificar, ler)
            except ErroConexao as e:
                erro = e
                # so vale tentar de novo se foi coisa de rede
                if e.tipo not in ("timeout", "outro"):
                    break
        raise erro

    def _get(self, url, verificar, ler):
        partes = urlsplit(url)
        caminho = partes.path or "/"
        if partes.query:
            caminho += "?" + partes.query

        if partes.scheme == "https":
            conn = http.client.HTTPSConnection(
                partes.hostname, partes.port, timeout=self.timeout, context=_contexto(verificar)
            )
        else:
            conn = http.client.HTTPConnection(partes.hostname, partes.port, timeout=self.timeout)

        try:
            conn.connect()
            # pega versao e certificado antes do getresponse, porque com Connection: close o sock some
            tls = conn.sock.version() if partes.scheme == "https" else None
            expira = emitido = None
            nomes = ()
            if partes.scheme == "https" and verificar:
                cert = conn.sock.getpeercert() or {}
                if cert.get("notAfter"):
                    expira = ssl.cert_time_to_seconds(cert["notAfter"])
                if cert.get("notBefore"):
                    emitido = ssl.cert_time_to_seconds(cert["notBefore"])
                nomes = tuple(v.lower() for t, v in cert.get("subjectAltName", ()) if t == "DNS")
            conn.request("GET", caminho, headers={
                "User-Agent": USER_AGENT,
                "Accept": "text/html,*/*;q=0.8",
                "Connection": "close",
            })
            resp = conn.getresponse()
            headers = {}
            cookies = []
            for k, v in resp.getheaders():
                k = k.lower()
                if k == "set-cookie":
                    cookies.append(v)
                headers[k] = f"{headers[k]}, {v}" if k in headers else v
            corpo = _ler_com_prazo(resp, ler, time.monotonic() + self.timeout * 2) if ler else b""
            return Resposta(url=url, status=resp.status, headers=headers, corpo=corpo, tls=tls, cookies=cookies, expira=expira, emitido=emitido, nomes=nomes)
        except ssl.SSLCertVerificationError as e:
            raise ErroConexao("certificado", e.verify_message or str(e)) from e
        except ssl.SSLError as e:
            raise ErroConexao("tls", e.reason or str(e)) from e
        except socket.gaierror as e:
            raise ErroConexao("dns", str(e)) from e
        except ConnectionRefusedError as e:
            raise ErroConexao("recusada") from e
        except TimeoutError as e:
            raise ErroConexao("timeout") from e
        except (OSError, http.client.HTTPException) as e:
            raise ErroConexao("outro", f"{type(e).__name__}: {e}") from e
        finally:
            conn.close()


    def aceita_tls_antigo(self, host, porta=443):
        """Tenta um handshake oferecendo so TLS 1.0 e 1.1. Devolve a versao aceita ou None.

        Levanta ErroConexao se nao der pra testar (conexao caiu, ou o OpenSSL local sem suporte).
        Esse teste so roda depois do handshake moderno ter funcionado, entao o servidor
        esta no ar: se ele fica mudo diante de um ClientHello TLS 1.0 (firewall/WAF que
        descarta), na pratica nao aceita a versao antiga.
        """
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        try:
            # o python avisa que TLSv1 e obsoleto; aqui e justamente o que a gente quer testar
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", DeprecationWarning)
                ctx.minimum_version = ssl.TLSVersion.TLSv1
                ctx.maximum_version = ssl.TLSVersion.TLSv1_1
            # sem isso o OpenSSL 3 nem tenta as versoes antigas
            ctx.set_ciphers("DEFAULT:@SECLEVEL=0")
        except (ValueError, ssl.SSLError) as e:
            raise ErroConexao("local", f"OpenSSL local sem suporte a TLS antigo: {e}") from e
        # nao precisa esperar o timeout cheio: o servidor ja respondeu ao handshake moderno
        espera = min(self.timeout, 6.0)
        try:
            with socket.create_connection((host, porta), timeout=espera) as sock, ctx.wrap_socket(sock, server_hostname=host) as tls:
                return tls.version()
        except ssl.SSLError as e:
            # NO_PROTOCOLS_AVAILABLE e o OpenSSL daqui se recusando a mandar TLS 1.0; nao e o servidor
            if getattr(e, "reason", None) == "NO_PROTOCOLS_AVAILABLE":
                raise ErroConexao("local", "OpenSSL local nao deixa oferecer TLS 1.0/1.1") from e
            return None
        except ConnectionResetError:
            # muito servidor simplesmente derruba a conexao quando nao aceita a versao
            return None
        except TimeoutError:
            # antes isso virava erro e mandava o dominio pra repescagem, que ficava lentissima
            return None
        except OSError as e:
            raise ErroConexao("outro", f"{type(e).__name__}: {e}") from e


def seguir(cliente, url, verificar=False, max_saltos=5, ler=0, inicio=None):
    """Segue redirects e devolve a ultima resposta. Se `inicio` vier, comeca dele sem baixar de novo."""
    resp = inicio or cliente.get(url, verificar=verificar, ler=ler)
    for _ in range(max_saltos):
        local = resp.headers.get("location")
        if resp.status not in REDIRECTS or not local:
            break
        resp = cliente.get(urljoin(resp.url, local), verificar=verificar, ler=ler)
    return resp


def avaliar_hsts(valor):
    if not valor:
        return Resultado("hsts", FAIL, "sem header Strict-Transport-Security")
    m = re.search(r"max-age\s*=\s*\"?(\d+)", valor, re.I)
    if not m or int(m.group(1)) == 0:
        return Resultado("hsts", FAIL, "max-age ausente ou zero")
    idade = int(m.group(1))
    if idade >= HSTS_MINIMO:
        extras = [x for x in ("includeSubDomains", "preload") if x.lower() in valor.lower()]
        return Resultado("hsts", PASS, "; ".join([f"max-age={idade}", *extras]))
    return Resultado("hsts", WARN, f"max-age={idade} (menos de 1 ano)")


def avaliar_headers(headers):
    # header duplicado (proxy + aplicacao) chega como "nosniff, nosniff"
    nosniff = "nosniff" in headers.get("x-content-type-options", "").lower()
    csp = headers.get("content-security-policy", "").lower()
    frame = "x-frame-options" in headers or "frame-ancestors" in csp

    # CSP que nao libera script inline nem eval: a que de fato segura um XSS
    estrita = bool(csp) and "'unsafe-inline'" not in csp and "'unsafe-eval'" not in csp
    if nosniff and frame:
        extras = [
            nome
            for nome, tem in (
                ("CSP", csp),
                ("CSP estrita", estrita),
                ("Referrer-Policy", "referrer-policy" in headers),
                ("Permissions-Policy", "permissions-policy" in headers),
                ("COOP", "cross-origin-opener-policy" in headers),
                ("CORP", "cross-origin-resource-policy" in headers),
                ("COEP", "cross-origin-embedder-policy" in headers),
            )
            if tem
        ]
        return Resultado("headers", PASS, "nosniff e anti-clickjacking" + (", com " + ", ".join(extras) if extras else ""))
    if nosniff or frame:
        falta = "anti-clickjacking" if nosniff else "X-Content-Type-Options"
        return Resultado("headers", WARN, f"falta {falta}")
    return Resultado("headers", FAIL, "sem X-Content-Type-Options nem anti-clickjacking")


# recurso ativo (script, iframe, css) carregado por http:// numa pagina https
ATIVO = re.compile(
    r"<(?:script|iframe|frame|embed|object)\b[^>]*?\s(?:src|data)\s*=\s*[\"']?http://"
    r"|<link\b(?=[^>]*rel\s*=\s*[\"']?stylesheet)[^>]*?\shref\s*=\s*[\"']?http://"
    r"|<form\b[^>]*?\saction\s*=\s*[\"']?http://",
    re.I,
)
# recurso passivo (imagem, audio, video): o navegador carrega mas avisa
PASSIVO = re.compile(r"<(?:img|audio|video|source)\b[^>]*?\ssrc\s*=\s*[\"']?http://", re.I)


SCRIPT_EXTERNO = re.compile(r"<script\b([^>]*?)\ssrc\s*=\s*[\"']?(?:https?:)?//([^/\"'>\s:]+)", re.I)


def scripts_de_fora(html, url):
    """Sites de fora de onde a pagina puxa script, e se todos vem com SRI (integrity).

    Cada site de fora e mais alguem que, se for invadido, roda codigo na pagina da
    prefeitura. Com SRI o navegador recusa o script se ele mudar."""
    host = (urlsplit(url).hostname or "").lower().removeprefix("www.")
    hosts, sem_sri = set(), 0
    for atributos, h in SCRIPT_EXTERNO.findall(html):
        h = h.lower()
        if h == host or h.endswith("." + host) or host.endswith("." + h.removeprefix("www.")):
            continue
        hosts.add(h)
        if "integrity" not in atributos.lower():
            sem_sri += 1
    return hosts, sem_sri == 0


SRC_SCRIPT = re.compile(r"<script\b[^>]*?\ssrc\s*=\s*[\"']?([^\"'>\s]+)", re.I)
ARQUIVO_JQUERY = re.compile(r"jquery(?:-(\d+(?:\.\d+)+))?(?:\.slim)?(?:\.min)?\.js", re.I)
VERSAO_NA_URL = re.compile(r"(?:[?&]ver(?:sion)?=|/jquery/|jquery@)v?(\d+\.\d+(?:\.\d+)?)", re.I)
JQUERY_SEGURO = (3, 5)  # antes do 3.5 tem XSS conhecido (CVE-2020-11022 e 11023)


def versao_jquery(html):
    """Versao do jQuery que a pagina carrega: None se nao carrega, "" se nao da pra saber.
    Com mais de um, fica a mais velha (e ela que abre a porta)."""
    versoes, achou = [], False
    for src in SRC_SCRIPT.findall(html):
        arquivo = urlsplit(src).path.rsplit("/", 1)[-1]
        m = ARQUIVO_JQUERY.fullmatch(arquivo)
        if not m:
            continue  # jquery-ui, jquery-migrate, plugins... nao sao o jquery
        achou = True
        v = m.group(1) or (VERSAO_NA_URL.search(src) or [None, None])[1]
        if v:
            versoes.append(tuple(int(x) for x in v.split(".")))
    if not achou:
        return None
    return ".".join(map(str, min(versoes))) if versoes else ""


# bibliotecas com XSS publicado. Versao que nao aparece no endereco fica de fora:
# so entra quem da pra provar que esta na versao com falha. O ?ver= do bootstrap nao
# vale (tema de WordPress poe ali a versao do tema), so o do jquery ui do proprio WP
BIBLIOTECAS = (
    # (nome, regex no endereco do script com a versao no grupo 1, versao tem falha?)
    (
        "jQuery UI",
        re.compile(r"jquery[-.]?ui[^/]*?[-.@/](\d+\.\d+\.\d+)|jqueryui/(\d+\.\d+\.\d+)/|/jquery/ui/[^?]*\?ver=(\d+\.\d+\.\d+)", re.I),
        lambda v: v < (1, 13, 2),  # CVE-2021-41182/41183/41184 e CVE-2022-31160
    ),
    (
        "Bootstrap",
        re.compile(r"bootstrap[-.@/](\d+\.\d+\.\d+)[^\s\"']*?\.js|/bootstrap/(\d+\.\d+\.\d+)/[^\s\"']*?\.js", re.I),
        lambda v: v < (3, 4, 1) or (4, 0, 0) <= v < (4, 3, 1),  # CVE-2019-8331 e as de 2018
    ),
    (
        "AngularJS",
        re.compile(r"angular(?:js)?[-.@/](1\.\d+\.\d+)|/angular\.js/(1\.\d+\.\d+)/", re.I),
        lambda v: True,  # a serie 1.x acabou em 2021 e tem XSS sem correcao
    ),
)


def bibliotecas_com_falha(html):
    achadas = {}
    for src in SRC_SCRIPT.findall(html):
        for nome, regex, falha in BIBLIOTECAS:
            m = regex.search(src)
            if not m:
                continue
            texto = next(g for g in m.groups() if g)
            v = tuple(int(x) for x in texto.split("."))
            if falha(v) and (nome not in achadas or v < achadas[nome][0]):
                achadas[nome] = (v, texto)
    return [f"{nome} {texto}" for nome, (_, texto) in sorted(achadas.items())]


LINK_HTTP = re.compile(r"<a\b[^>]*?\shref\s*=\s*[\"']?http://([^/\"'>\s:?#]+)", re.I)


def links_internos_http(html, url):
    """Links da pagina pra propria prefeitura ainda com http://. Sem HSTS, cada clique
    volta pro endereco sem criptografia (e quem esta no meio do caminho pode mexer)."""
    host = (urlsplit(url).hostname or "").lower().removeprefix("www.")
    return sum(1 for h in LINK_HTTP.findall(html) if h.lower().removeprefix("www.") == host)


def _sobre_scripts(html, url):
    hosts, com_sri = scripts_de_fora(html, url)
    jq = versao_jquery(html)
    extra = "" if jq is None else f"; jQuery {jq or 'sem versao'}"
    falhas = bibliotecas_com_falha(html)
    if falhas:
        extra += "; com falha conhecida: " + ", ".join(falhas)
    links = links_internos_http(html, url)
    if links:
        extra += f"; {links} link(s) interno(s) por http"
    if not hosts:
        return "; nenhum script de fora" + extra
    return f"; scripts de {len(hosts)} site(s) de fora" + (", todos com SRI" if com_sri else "") + extra


def avaliar_conteudo_misto(resp):
    if not resp.url.startswith("https://"):
        return Resultado("conteudo_misto", FAIL, "a pagina final e servida sem HTTPS")
    html = resp.corpo.decode("utf-8", "replace")
    if "<" not in html:
        return Resultado("conteudo_misto", ERROR, "pagina sem HTML pra analisar")
    ativos = len(ATIVO.findall(html))
    passivos = len(PASSIVO.findall(html))
    if ativos:
        return Resultado("conteudo_misto", FAIL, f"{ativos} script(s), iframe(s) ou formulario(s) por http://")
    if passivos:
        return Resultado("conteudo_misto", WARN, f"{passivos} imagem(ns) ou midia(s) por http://" + _sobre_scripts(html, resp.url))
    return Resultado("conteudo_misto", PASS, "nenhum recurso carregado sem criptografia" + _sobre_scripts(html, resp.url))


def _atributos_cookie(cookie):
    nome = cookie.split("=", 1)[0].strip()
    attrs = {a.strip().split("=", 1)[0].lower() for a in cookie.split(";")[1:]}
    return nome, attrs


def avaliar_cookies(cookies):
    if not cookies:
        return Resultado("cookies", PASS, "a pagina inicial nao define cookies")
    sem_secure, sem_httponly, sem_samesite = [], [], []
    for c in cookies:
        nome, attrs = _atributos_cookie(c)
        if "secure" not in attrs:
            sem_secure.append(nome)
        if "httponly" not in attrs:
            sem_httponly.append(nome)
        if "samesite" not in attrs:
            sem_samesite.append(nome)
    if sem_secure:
        return Resultado("cookies", FAIL, f"{len(sem_secure)} de {len(cookies)} cookie(s) sem Secure: {', '.join(sem_secure[:3])}")
    if sem_httponly:
        return Resultado("cookies", WARN, f"{len(sem_httponly)} de {len(cookies)} cookie(s) sem HttpOnly")
    detalhe = f"{len(cookies)} cookie(s) com Secure e HttpOnly"
    # SameSite protege contra outro site disparar acao em nome de quem esta logado (CSRF)
    if sem_samesite:
        detalhe += f"; {len(sem_samesite)} sem SameSite"
    return Resultado("cookies", PASS, detalhe)


def avaliar_validade(expira, agora=None, emitido=None):
    """Complementa o check de HTTPS: certificado valido mas vencendo logo vira parcial."""
    if expira is None:
        return Resultado("https", PASS, "certificado valido")
    dias = round((expira - (agora or time.time())) / 86400)
    # duracao total: certificado de ate ~3 meses quase sempre e renovado sozinho (ACME)
    duracao = f"; certificado de {round((expira - emitido) / 86400)} dias" if emitido else ""
    if dias < CERT_DIAS_AVISO:
        return Resultado("https", WARN, f"certificado valido, mas vence em {dias} dia(s){duracao}")
    return Resultado("https", PASS, f"certificado valido por mais {dias} dias{duracao}")


def cobre_com_e_sem_www(nomes, host):
    """O certificado vale pro endereco com e sem www? Quem digita o outro nao toma erro."""
    host = host.lower()
    outro = host.removeprefix("www.") if host.startswith("www.") else "www." + host

    def cobre(nome):
        return any(n == nome or (n.startswith("*.") and nome.split(".", 1)[-1] == n[2:]) for n in nomes)

    return bool(nomes) and cobre(host) and cobre(outro)


def avaliar_security_txt(resp):
    tipo = resp.headers.get("content-type", "").lower()
    if resp.status != 200:
        return Resultado("security_txt", FAIL, f"nao encontrado (HTTP {resp.status})")
    if "text/html" in tipo:
        # muito site devolve a home com 200 pra qualquer caminho
        return Resultado("security_txt", FAIL, "caminho devolve uma pagina HTML")
    texto = resp.corpo.decode("utf-8", "replace").lower()
    linhas = [linha.strip() for linha in texto.splitlines()]
    if any(linha.startswith("contact:") for linha in linhas):
        # a RFC 9116 exige Expires, pra ninguem confiar num contato abandonado
        if any(linha.startswith("expires:") for linha in linhas):
            return Resultado("security_txt", PASS, "arquivo com Contact e Expires")
        return Resultado("security_txt", PASS, "arquivo com Contact, sem Expires")
    return Resultado("security_txt", FAIL, "arquivo sem campo Contact")


# "Apache/2.4.29", "PHP/7.4.3", "nginx/1.18.0", "Microsoft-IIS/10.0"
COM_VERSAO = re.compile(r"[a-z][\w.!-]*[/ ]v?\d+(?:\.\d+)+", re.I)
GERADOR = re.compile(r"<meta[^>]+name\s*=\s*[\"']generator[\"'][^>]*content\s*=\s*[\"']([^\"']+)", re.I)
GERADOR_INVERTIDO = re.compile(r"<meta[^>]+content\s*=\s*[\"']([^\"']+)[\"'][^>]*name\s*=\s*[\"']generator", re.I)


# quem coleta dado de navegacao do cidadao pra fora (LGPD): analytics, pixel de anuncio, gravacao de sessao
RASTREADORES = {
    "google-analytics.com": "Google Analytics",
    "googletagmanager.com": "Google Tag Manager",
    "doubleclick.net": "DoubleClick",
    "connect.facebook.net": "Facebook",
    "facebook.com/tr": "Facebook",
    "hotjar.com": "Hotjar",
    "clarity.ms": "Microsoft Clarity",
    "analytics.tiktok.com": "TikTok",
    "snap.licdn.com": "LinkedIn",
    "mc.yandex.ru": "Yandex",
    "static.ads-twitter.com": "Twitter",
}
LINK = re.compile(r"<a\b([^>]*)>(.*?)</a>", re.I | re.S)
PRIVACIDADE = re.compile(r"privacidade|lgpd|prote[cç][aã]o\s+de\s+dados|protecao-de-dados|protecao_de_dados", re.I)
IFRAME = re.compile(r"<iframe\b[^>]*?\ssrc\s*=\s*[\"']?(?:https?:)?//([^/\"'>\s:]+)", re.I)


ESTILO = re.compile(r"<link\b(?=[^>]*rel\s*=\s*[\"']?(?:stylesheet|preload))[^>]*?\shref\s*=\s*[\"']?(?:https?:)?//([^/\"'>\s:]+)", re.I)
IMPORT_CSS = re.compile(r"@import\s+(?:url\()?[\"']?(?:https?:)?//([^/\"'>\s:)]+)", re.I)


def _de_fora(hosts, url):
    host = (urlsplit(url).hostname or "").lower().removeprefix("www.")
    fora = set()
    for h in hosts:
        h = h.lower()
        if h == host or h.endswith("." + host) or host.endswith("." + h.removeprefix("www.")):
            continue
        fora.add(h)
    return fora


def estilos_de_fora(html, url):
    """Sites de fora de onde vem CSS e fonte (Google Fonts e afins). Cada um recebe o
    IP de quem abre a pagina, sem aviso nenhum."""
    return _de_fora(ESTILO.findall(html) + IMPORT_CSS.findall(html), url)


def iframes_de_fora(html, url):
    """Sites de fora embutidos na pagina (video, rede social, mapa...). Cada um
    ja recebe a visita do cidadao, com cookie dele, antes de ele clicar em nada."""
    return _de_fora(IFRAME.findall(html), url)


ENCARREGADO = re.compile(r"encarregad[oa]|\bDPO\b|data protection officer", re.I)


def avaliar_privacidade(resp):
    """LGPD na pagina inicial: rastreador de terceiro, link pra politica de privacidade e
    o encarregado (art. 41: identidade e contato tem que estar publicos, de preferencia no site).
    Peso 0 na nota base, so conta como detalhe."""
    html = resp.corpo.decode("utf-8", "replace")
    if "<" not in html:
        return Resultado("privacidade", ERROR, "pagina sem HTML pra analisar")
    baixo = html.lower()
    rastreadores = sorted({nome for chave, nome in RASTREADORES.items() if chave in baixo})
    politica = any(PRIVACIDADE.search(attrs + " " + texto) for attrs, texto in LINK.findall(html))
    encarregado = bool(ENCARREGADO.search(html))
    iframes = len(iframes_de_fora(html, resp.url))
    estilos = len(estilos_de_fora(html, resp.url))
    partes = [
        "rastreadores: " + ", ".join(rastreadores) if rastreadores else "sem rastreadores",
        "com link de privacidade" if politica else "sem link de privacidade",
        "encarregado indicado" if encarregado else "sem encarregado na pagina",
        f"{iframes} site(s) de fora embutido(s)" if iframes else "nada de fora embutido",
        f"estilo/fonte de {estilos} site(s) de fora" if estilos else "estilo e fonte da propria prefeitura",
    ]
    falhas = bool(rastreadores) + (not politica)
    status = PASS if not falhas else WARN if falhas == 1 else FAIL
    return Resultado("privacidade", status, "; ".join(partes))


def avaliar_versao_exposta(resp):
    """Mostrar a versao exata do servidor ou do sistema do site entrega pro atacante a
    lista de falhas conhecidas daquela versao. O nome sozinho ("nginx") e bem menos grave."""
    html = resp.corpo.decode("utf-8", "replace") if resp.corpo else ""
    fontes = [resp.headers.get(h, "") for h in ("server", "x-powered-by", "x-aspnet-version", "x-aspnetmvc-version")]
    gerador = GERADOR.search(html) or GERADOR_INVERTIDO.search(html)
    if gerador:
        fontes.append(gerador.group(1))
    if resp.headers.get("x-aspnet-version"):
        fontes.append("ASP.NET/" + resp.headers["x-aspnet-version"])
    versoes = []
    for f in fontes:
        for m in COM_VERSAO.finditer(f):
            if m.group(0) not in versoes:
                versoes.append(m.group(0))
    if versoes:
        return Resultado("versao_exposta", FAIL, "mostra a versao: " + ", ".join(versoes[:3]))
    nomes = [f.split("/")[0].strip() for f in fontes if f.strip()]
    if nomes:
        return Resultado("versao_exposta", PASS, "mostra so o nome: " + ", ".join(dict.fromkeys(nomes[:3])))
    return Resultado("versao_exposta", PASS, "nao mostra o software")


def _checar_redirect(host, cliente, tem_https):
    url = f"http://{host}/"
    try:
        resp = cliente.get(url, verificar=False)
        codigos = []
        for _ in range(5):
            local = resp.headers.get("location")
            if resp.status not in REDIRECTS or not local:
                break
            codigos.append(resp.status)
            url = urljoin(url, local)
            if url.startswith("https://"):
                # 301/308 o navegador guarda e nem tenta mais o http; 302/307 pergunta toda vez
                tipo = "permanente" if all(c in (301, 308) for c in codigos) else "temporario"
                return Resultado("redirect", PASS, f"redireciona para {url} ({tipo}, {'/'.join(map(str, codigos))})"), True
            resp = cliente.get(url, verificar=False)
    except ErroConexao as e:
        # porta 80 fechada/filtrada nao e problema se o HTTPS funciona
        if tem_https and e.tipo in ("recusada", "timeout"):
            return Resultado("redirect", PASS, "porta 80 nao responde, so HTTPS"), False
        if e.tipo in ("recusada", "dns"):
            return Resultado("redirect", FAIL, f"HTTP indisponivel ({e.tipo})"), False
        return Resultado("redirect", ERROR, str(e)), False

    if 200 <= resp.status < 300:
        return Resultado("redirect", FAIL, "site responde em HTTP sem redirecionar"), True
    return Resultado("redirect", FAIL, f"HTTP nao redireciona (HTTP {resp.status})"), True


def checar_web(host, cliente):
    """Roda todos os checks web. Devolve (acessivel, lista de Resultado)."""
    resultados = []
    resp_https = None
    cert_ok = False
    erro_https = None

    # o corpo ja vem nessa primeira requisicao, pra nao precisar baixar a pagina de novo
    try:
        resp_https = cliente.get(f"https://{host}/", verificar=True, ler=CORPO_MAXIMO)
        cert_ok = True
        validade = avaliar_validade(resp_https.expira, emitido=resp_https.emitido)
        if cobre_com_e_sem_www(resp_https.nomes, host):
            validade = Resultado("https", validade.status, validade.detalhe + "; vale com e sem www")
        resultados.append(validade)
    except ErroConexao as e:
        erro_https = e
        if e.tipo == "certificado":
            resultados.append(Resultado("https", FAIL, f"certificado invalido: {e.msg}"))
            try:
                resp_https = cliente.get(f"https://{host}/", verificar=False, ler=CORPO_MAXIMO)
            except ErroConexao:
                pass
        elif e.tipo in ("recusada", "dns"):
            resultados.append(Resultado("https", FAIL, "nao responde em HTTPS"))
        elif e.tipo == "tls":
            resultados.append(Resultado("https", FAIL, f"falha no handshake TLS: {e.msg}"))
        else:
            resultados.append(Resultado("https", ERROR, str(e)))

    redirect, http_respondeu = _checar_redirect(host, cliente, resp_https is not None)
    resultados.append(redirect)

    # TLS negociado
    if resp_https is not None:
        if resp_https.tls in TLS_OK:
            resultados.append(Resultado("tls", PASS, resp_https.tls))
        else:
            resultados.append(Resultado("tls", FAIL, f"negociou {resp_https.tls}"))
    elif erro_https is not None and erro_https.tipo == "tls":
        # o cliente exige TLS 1.2+, entao handshake falho geralmente e servidor antigo
        resultados.append(Resultado("tls", FAIL, "nao negocia TLS 1.2 ou superior"))
    elif erro_https is not None and erro_https.tipo in ("timeout", "outro"):
        resultados.append(Resultado("tls", ERROR, str(erro_https)))
    else:
        resultados.append(Resultado("tls", FAIL, "sem HTTPS"))

    # TLS antigo: o servidor ainda aceita 1.0 ou 1.1?
    if resp_https is not None or (erro_https is not None and erro_https.tipo == "tls"):
        try:
            antigo = cliente.aceita_tls_antigo(host)
            if antigo:
                resultados.append(Resultado("tls_antigo", FAIL, f"ainda aceita {antigo}"))
            else:
                resultados.append(Resultado("tls_antigo", PASS, "recusa TLS 1.0 e 1.1"))
        except ErroConexao as e:
            resultados.append(Resultado("tls_antigo", ERROR, str(e)))
    elif erro_https is not None and erro_https.tipo in ("timeout", "outro"):
        resultados.append(Resultado("tls_antigo", ERROR, str(erro_https)))
    else:
        resultados.append(Resultado("tls_antigo", FAIL, "sem HTTPS"))

    # HSTS so conta com certificado valido, navegador ignora no resto
    if cert_ok:
        resultados.append(avaliar_hsts(resp_https.headers.get("strict-transport-security")))
    else:
        resultados.append(Resultado("hsts", FAIL, "sem HTTPS valido"))

    # pagina final, depois dos redirects (reaproveita a resposta https quando ela ja e a final)
    try:
        if resp_https is None and not http_respondeu and erro_https is not None and redirect.status == ERROR:
            # nem https nem http responderam: tentar a home pela terceira vez so gasta tempo
            raise erro_https
        if resp_https is not None:
            final = seguir(cliente, None, ler=CORPO_MAXIMO, inicio=resp_https)
        else:
            final = seguir(cliente, f"http://{host}/", ler=CORPO_MAXIMO)
        resultados.append(avaliar_headers(final.headers))
        resultados.append(avaliar_conteudo_misto(final))
        cookies = (resp_https.cookies if resp_https is not None else []) + (final.cookies if final is not resp_https else [])
        resultados.append(avaliar_cookies(cookies))
        resultados.append(avaliar_versao_exposta(final))
        resultados.append(avaliar_privacidade(final))
    except ErroConexao as e:
        for nome in ("headers", "conteudo_misto", "cookies", "versao_exposta", "privacidade"):
            resultados.append(Resultado(nome, ERROR, str(e)))

    if resp_https is not None:
        try:
            resp = seguir(cliente, f"https://{host}/.well-known/security.txt", max_saltos=3, ler=32768)
            resultados.append(avaliar_security_txt(resp))
        except ErroConexao as e:
            resultados.append(Resultado("security_txt", ERROR, str(e)))
    else:
        resultados.append(Resultado("security_txt", FAIL, "sem HTTPS"))

    acessivel = resp_https is not None or http_respondeu
    return acessivel, resultados
