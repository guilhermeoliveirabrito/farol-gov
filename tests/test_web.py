from farol.checks import ERROR, FAIL, PASS, WARN
from farol.checks.web import ErroConexao, avaliar_headers, avaliar_hsts, avaliar_security_txt, checar_web
from tests.fakes import FakeCliente, resp

HOST = "www.cidade.sp.gov.br"
HTTPS = f"https://{HOST}/"
HTTP = f"http://{HOST}/"
SEC_TXT = f"https://{HOST}/.well-known/security.txt"

HEADERS_BONS = {
    "strict-transport-security": "max-age=31536000; includeSubDomains",
    "x-content-type-options": "nosniff",
    "x-frame-options": "SAMEORIGIN",
}


def _por_check(resultados):
    return {r.check: r for r in resultados}


def test_hsts():
    assert avaliar_hsts("max-age=63072000; preload").status == PASS
    assert avaliar_hsts('max-age="31536000"').status == PASS
    assert avaliar_hsts("max-age=86400").status == WARN
    assert avaliar_hsts("max-age=0").status == FAIL
    assert avaliar_hsts("").status == FAIL


def test_headers():
    assert avaliar_headers({"x-content-type-options": "nosniff", "x-frame-options": "DENY"}).status == PASS
    assert avaliar_headers({
        "x-content-type-options": "nosniff",
        "content-security-policy": "default-src 'self'; frame-ancestors 'none'",
    }).status == PASS
    assert avaliar_headers({"x-content-type-options": "nosniff, nosniff", "x-frame-options": "DENY"}).status == PASS
    assert avaliar_headers({"x-frame-options": "DENY"}).status == WARN
    assert avaliar_headers({"content-security-policy": "default-src 'self'"}).status == FAIL


def test_security_txt():
    ok = resp(SEC_TXT, headers={"content-type": "text/plain"}, corpo=b"Contact: mailto:seg@cidade.sp.gov.br\n")
    assert avaliar_security_txt(ok).status == PASS

    # site que devolve a home pra qualquer caminho
    html = resp(SEC_TXT, headers={"content-type": "text/html; charset=utf-8"}, corpo=b"<html>contact: x</html>")
    assert avaliar_security_txt(html).status == FAIL

    assert avaliar_security_txt(resp(SEC_TXT, status=404)).status == FAIL


def test_site_bem_configurado():
    cliente = FakeCliente({
        HTTPS: resp(HTTPS, headers=HEADERS_BONS),
        HTTP: resp(HTTP, status=301, headers={"location": HTTPS}),
        SEC_TXT: resp(SEC_TXT, headers={"content-type": "text/plain"}, corpo=b"Contact: mailto:a@b.c"),
    })
    acessivel, resultados = checar_web(HOST, cliente)
    r = _por_check(resultados)

    assert acessivel
    # privacidade e so detalhe e a pagina de teste nao tem link de privacidade
    assert all(x.status == PASS for x in resultados if x.check != "privacidade"), resultados
    assert r["tls"].detalhe == "TLSv1.3"
    assert r["redirect"].detalhe.endswith("(permanente, 301)")


def test_certificado_invalido():
    cliente = FakeCliente({
        (HTTPS, True): ErroConexao("certificado", "certificate has expired"),
        (HTTPS, False): resp(HTTPS, headers=HEADERS_BONS, tls="TLSv1.2"),
        HTTP: resp(HTTP, status=302, headers={"location": HTTPS}),
    })
    _, resultados = checar_web(HOST, cliente)
    r = _por_check(resultados)

    assert r["https"].status == FAIL
    assert "expired" in r["https"].detalhe
    assert r["tls"].status == PASS
    # navegador ignora HSTS com certificado invalido
    assert r["hsts"].status == FAIL


def test_so_http():
    cliente = FakeCliente({HTTP: resp(HTTP, headers={})})
    acessivel, resultados = checar_web(HOST, cliente)
    r = _por_check(resultados)

    assert acessivel
    assert r["https"].status == FAIL
    assert r["redirect"].status == FAIL
    assert r["tls"].status == FAIL
    assert r["security_txt"].status == FAIL


def test_redirect_em_dois_saltos():
    www = "http://cidade.sp.gov.br/"
    host = "cidade.sp.gov.br"
    cliente = FakeCliente({
        f"https://{host}/": resp(f"https://{host}/", headers=HEADERS_BONS),
        www: resp(www, status=301, headers={"location": "http://www.cidade.sp.gov.br/"}),
        HTTP: resp(HTTP, status=301, headers={"location": "https://www.cidade.sp.gov.br/inicio"}),
    })
    _, resultados = checar_web(host, cliente)
    assert _por_check(resultados)["redirect"].status == PASS


def test_porta_80_fechada_nao_penaliza():
    cliente = FakeCliente({
        HTTPS: resp(HTTPS, headers=HEADERS_BONS),
        HTTP: ErroConexao("timeout"),
    })
    _, resultados = checar_web(HOST, cliente)
    assert _por_check(resultados)["redirect"].status == PASS


def test_tls_antigo():
    cliente = FakeCliente({
        HTTPS: ErroConexao("tls", "UNSUPPORTED_PROTOCOL"),
        HTTP: resp(HTTP),
    })
    _, resultados = checar_web(HOST, cliente)
    r = _por_check(resultados)
    assert r["https"].status == FAIL
    assert r["tls"].status == FAIL


def test_timeout_vira_error():
    cliente = FakeCliente({HTTPS: ErroConexao("timeout"), HTTP: ErroConexao("timeout")})
    acessivel, resultados = checar_web(HOST, cliente)
    r = _por_check(resultados)
    assert not acessivel
    assert r["https"].status == ERROR
    assert r["tls"].status == ERROR


def test_conteudo_misto():
    from farol.checks.web import avaliar_conteudo_misto
    ok = resp(HTTPS, corpo=b'<html><script src="https://cdn/x.js"></script><a href="http://outro.gov.br">link</a></html>')
    assert avaliar_conteudo_misto(ok).status == PASS

    script = resp(HTTPS, corpo=b'<html><script type="text/javascript" src="http://cdn/x.js"></script></html>')
    assert avaliar_conteudo_misto(script).status == FAIL

    css = resp(HTTPS, corpo=b"<link href='http://x/a.css' rel='stylesheet'>")
    assert avaliar_conteudo_misto(css).status == FAIL

    imagem = resp(HTTPS, corpo=b"<img alt=logo src=http://x/logo.png>")
    assert avaliar_conteudo_misto(imagem).status == WARN

    assert avaliar_conteudo_misto(resp(HTTP, corpo=b"<html>")).status == FAIL
    assert avaliar_conteudo_misto(resp(HTTPS, corpo=b"")).status == ERROR


def test_cookies():
    from farol.checks.web import avaliar_cookies
    assert avaliar_cookies([]).status == PASS
    assert avaliar_cookies(["s=1; Path=/; Secure; HttpOnly; SameSite=Lax"]).status == PASS
    assert avaliar_cookies(["s=1; Secure"]).status == WARN
    # o Expires tem virgula, nao pode confundir o parser
    r = avaliar_cookies(["PHPSESSID=abc; expires=Wed, 21 Oct 2026 07:28:00 GMT; path=/"])
    assert r.status == FAIL
    assert "PHPSESSID" in r.detalhe


def test_certificado_vencendo():
    from farol.checks.web import avaliar_validade
    agora = 1_800_000_000
    assert avaliar_validade(agora + 90 * 86400, agora).status == PASS
    vencendo = avaliar_validade(agora + 5 * 86400, agora)
    assert vencendo.status == WARN
    assert "5 dia" in vencendo.detalhe


def test_tls_antigo_aceito():
    cliente = FakeCliente({
        HTTPS: resp(HTTPS, headers=HEADERS_BONS),
        HTTP: resp(HTTP, status=301, headers={"location": HTTPS}),
    }, tls_antigo="TLSv1.1")
    _, resultados = checar_web(HOST, cliente)
    r = _por_check(resultados)
    assert r["tls_antigo"].status == FAIL
    assert "TLSv1.1" in r["tls_antigo"].detalhe


def test_pagina_inicial_nao_e_baixada_duas_vezes():
    cliente = FakeCliente({
        HTTPS: resp(HTTPS, headers=HEADERS_BONS),
        HTTP: resp(HTTP, status=301, headers={"location": HTTPS}),
        SEC_TXT: resp(SEC_TXT, status=404),
    })
    checar_web(HOST, cliente)
    assert [u for u, _ in cliente.chamadas].count(HTTPS) == 1


def test_cookies_da_primeira_resposta_contam():
    final = "https://www.cidade.sp.gov.br/portal/"
    cliente = FakeCliente({
        HTTPS: resp(HTTPS, status=302, headers={"location": final}, cookies=["sessao=1; path=/"]),
        final: resp(final, headers=HEADERS_BONS),
        HTTP: resp(HTTP, status=301, headers={"location": HTTPS}),
    })
    _, resultados = checar_web(HOST, cliente)
    assert _por_check(resultados)["cookies"].status == FAIL


def test_tls_antigo_servidor_mudo_conta_como_recusa():
    # servidor que aceita o TCP e nunca responde o ClientHello antigo (firewall que descarta)
    import socket
    import threading

    from farol.checks.web import ClienteHTTP

    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen()
    conexoes = []
    threading.Thread(target=lambda: conexoes.append(srv.accept()), daemon=True).start()
    try:
        assert ClienteHTTP(timeout=0.3).aceita_tls_antigo("127.0.0.1", srv.getsockname()[1]) is None
    finally:
        srv.close()


def test_leitura_do_corpo_para_no_prazo():
    import time

    from farol.checks.web import _ler_com_prazo

    class Gotejando:
        # servidor que manda um byte de cada vez, pra sempre
        def read1(self, n):
            time.sleep(0.01)
            return b"x"

    inicio = time.monotonic()
    corpo = _ler_com_prazo(Gotejando(), 512 * 1024, time.monotonic() + 0.1)
    assert time.monotonic() - inicio < 0.3
    assert 0 < len(corpo) < 100


def test_site_fora_do_ar_nao_tenta_a_home_tres_vezes():
    from tests.fakes import FakeCliente

    class Morto(FakeCliente):
        def get(self, url, verificar=True, ler=0):
            self.chamadas.append(url)
            raise ErroConexao("timeout")

    cliente = Morto({})
    acessivel, resultados = checar_web("www.morto.sp.gov.br", cliente)
    assert not acessivel
    assert len(cliente.chamadas) == 2  # uma no https, uma no http
    assert {r.check for r in resultados} >= {"headers", "conteudo_misto", "cookies"}


def test_versao_exposta():
    from farol.checks.web import avaliar_versao_exposta

    r = avaliar_versao_exposta(resp("https://x/", headers={"server": "Apache/2.4.29 (Ubuntu)", "x-powered-by": "PHP/7.4.3"}))
    assert r.status == FAIL and "Apache/2.4.29" in r.detalhe and "PHP/7.4.3" in r.detalhe
    html = b'<html><head><meta name="generator" content="WordPress 6.4.3"></head></html>'
    assert avaliar_versao_exposta(resp("https://x/", corpo=html)).status == FAIL
    r = avaliar_versao_exposta(resp("https://x/", headers={"server": "nginx"}))
    assert r.status == PASS and r.detalhe == "mostra so o nome: nginx"
    assert avaliar_versao_exposta(resp("https://x/")).detalhe == "nao mostra o software"
    # "cloudflare" ou cabecalho com data nao conta como versao
    assert avaliar_versao_exposta(resp("https://x/", headers={"server": "cloudflare"})).status == PASS


def test_cookies_sem_samesite_e_security_txt_sem_expires():
    from farol.checks.web import avaliar_cookies

    r = avaliar_cookies(["a=1; Secure; HttpOnly", "b=2; Secure; HttpOnly; SameSite=Lax"])
    assert r.status == PASS and r.detalhe.endswith("1 sem SameSite")
    r = avaliar_security_txt(resp("https://x/.well-known/security.txt", headers={"content-type": "text/plain"}, corpo=b"Contact: mailto:a@b"))
    assert r.status == PASS and r.detalhe == "arquivo com Contact, sem Expires"
    corpo = b"Contact: mailto:a@b\nExpires: 2027-01-01T00:00:00Z"
    r = avaliar_security_txt(resp("https://x/.well-known/security.txt", headers={"content-type": "text/plain"}, corpo=corpo))
    assert r.detalhe == "arquivo com Contact e Expires"


def test_scripts_de_fora_e_sri():
    from farol.checks.web import avaliar_conteudo_misto, scripts_de_fora

    html = (
        '<script src="/js/app.js"></script>'
        '<script src="https://www.cidade.sp.gov.br/a.js"></script>'
        '<script src="https://cdn.jsdelivr.net/x.js" integrity="sha384-abc"></script>'
        '<script src="//www.googletagmanager.com/gtm.js"></script>'
    )
    hosts, com_sri = scripts_de_fora(html, "https://www.cidade.sp.gov.br/")
    assert hosts == {"cdn.jsdelivr.net", "www.googletagmanager.com"} and not com_sri
    r = avaliar_conteudo_misto(resp("https://www.cidade.sp.gov.br/", corpo=b"<html><p>oi</p></html>"))
    assert r.detalhe.endswith("; nenhum script de fora")


def test_csp_estrita_e_duracao_do_certificado():
    from farol.checks.web import avaliar_validade

    h = {"x-content-type-options": "nosniff", "content-security-policy": "default-src 'self'; frame-ancestors 'self'"}
    assert "CSP estrita" in avaliar_headers(h).detalhe
    h["content-security-policy"] += "; script-src 'self' 'unsafe-inline'"
    assert "CSP estrita" not in avaliar_headers(h).detalhe
    r = avaliar_validade(1000 * 86400, agora=940 * 86400, emitido=910 * 86400)
    assert r.detalhe == "certificado valido por mais 60 dias; certificado de 90 dias"


def test_privacidade():
    from farol.checks.web import avaliar_privacidade

    limpo = b'<html><footer><a href="/lgpd">LGPD</a> Encarregado: Fulano</footer></html>'
    r = avaliar_privacidade(resp(HTTPS, corpo=limpo))
    assert r.status == PASS
    assert r.detalhe == "sem rastreadores; com link de privacidade; encarregado indicado; nada de fora embutido; estilo e fonte da propria prefeitura"
    sujo = (
        b"<html><script async src='https://www.googletagmanager.com/gtag/js?id=G-1'></script><a href='/x'>Inicio</a>"
        b"<iframe src='https://www.youtube.com/embed/x'></iframe><iframe src='https://www.facebook.com/plugins/page.php'></iframe>"
        b"<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Inter'><link rel=preconnect href='https://fonts.gstatic.com'>"
        b"<link rel='stylesheet' href='/css/site.css'></html>"
    )
    r = avaliar_privacidade(resp(HTTPS, corpo=sujo))
    assert r.status == FAIL
    assert r.detalhe.startswith("rastreadores: Google Tag Manager; sem link de privacidade")
    assert r.detalhe.endswith("2 site(s) de fora embutido(s); estilo/fonte de 1 site(s) de fora")


def test_versao_jquery():
    from farol.checks.web import versao_jquery

    assert versao_jquery("<script src='/a.js'></script>") is None
    assert versao_jquery("<script src='/js/jquery-1.12.4.min.js'></script>") == "1.12.4"
    wp = "<script src='/wp-includes/js/jquery/jquery.min.js?ver=3.7.1'></script><script src='/wp-includes/js/jquery/jquery-migrate.min.js?ver=3.4.1'></script>"
    assert versao_jquery(wp) == "3.7.1"
    assert versao_jquery("<script src='https://cdnjs.cloudflare.com/ajax/libs/jquery/3.4.1/jquery.min.js'></script>") == "3.4.1"
    assert versao_jquery("<script src='/js/jquery.js'></script>") == ""
    # dois jquery: vale o mais velho
    assert versao_jquery("<script src='/jquery-3.6.0.js'></script><script src='/jquery-1.8.3.min.js'></script>") == "1.8.3"


def test_certificado_com_e_sem_www():
    from farol.checks.web import cobre_com_e_sem_www

    assert cobre_com_e_sem_www(("cidade.sp.gov.br", "www.cidade.sp.gov.br"), "www.cidade.sp.gov.br")
    assert cobre_com_e_sem_www(("cidade.sp.gov.br", "*.cidade.sp.gov.br"), "cidade.sp.gov.br")
    assert not cobre_com_e_sem_www(("www.cidade.sp.gov.br",), "www.cidade.sp.gov.br")
    assert not cobre_com_e_sem_www((), "cidade.sp.gov.br")


def test_bibliotecas_com_falha():
    from farol.checks.web import bibliotecas_com_falha

    html = (
        "<script src='/js/jquery-ui-1.12.1.min.js'></script>"
        "<script src='https://maxcdn.bootstrapcdn.com/bootstrap/3.3.7/js/bootstrap.min.js'></script>"
        "<script src='https://ajax.googleapis.com/ajax/libs/angularjs/1.8.2/angular.min.js'></script>"
    )
    assert bibliotecas_com_falha(html) == ["AngularJS 1.8.2", "Bootstrap 3.3.7", "jQuery UI 1.12.1"]
    ok = (
        "<script src='/wp-includes/js/jquery/ui/core.min.js?ver=1.13.3'></script>"
        "<script src='https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js'></script>"
        "<script src='/js/bootstrap.min.js'></script>"  # sem versao: nao acusa
    )
    assert bibliotecas_com_falha(ok) == []
    assert bibliotecas_com_falha("<script src='/libs/bootstrap-4.1.3/js/bootstrap.min.js'></script>") == ["Bootstrap 4.1.3"]
    # ?ver= de tema nao diz a versao do bootstrap
    assert bibliotecas_com_falha("<script src='/tema/js/bootstrap.min.js?ver=1.0.2'></script>") == []


def test_links_internos_http():
    from farol.checks.web import links_internos_http

    html = "<a href='http://www.cidade.sp.gov.br/noticias'>a</a><a href='http://outro.gov.br/'>b</a><a href='https://cidade.sp.gov.br/'>c</a>"
    assert links_internos_http(html, "https://cidade.sp.gov.br/") == 1
