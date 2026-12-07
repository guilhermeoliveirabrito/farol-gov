import importlib.util
import json
from pathlib import Path

ARQUIVO = Path(__file__).resolve().parent.parent / "scripts" / "montar_site.py"
spec = importlib.util.spec_from_file_location("montar_site", ARQUIVO)
montar_site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(montar_site)

from farol.nota import PESOS  # noqa: E402


def test_ordem_dos_checks_bate_com_os_pesos():
    # se alguem adicionar um check novo e esquecer daqui, a pagina mostra o status errado
    assert list(PESOS) == montar_site.CHECKS


def _resultado(ibge, uf, status="pass"):
    return {
        "ibge": ibge, "municipio": "Cidade", "uf": uf, "dominio": "www.cidade.gov.br",
        "lat": -8.05, "lon": -34.88, "nota": 90.0, "conceito": "A",
        "acessivel": True, "ranking": True, "avisos": ["dominio_alternativo"],
        "checks": {c: {"status": status, "detalhe": f"detalhe {c}"} for c in PESOS},
    }


def test_resumo_compacto():
    dados = {"gerado_em": "2026-11-13T00:00:00+00:00", "total": 2, "resultados": [
        _resultado("2611606", "PE"),
        _resultado("3550308", "SP", status="warn"),
    ]}
    resumo, por_uf, evolucao = montar_site.resumir(dados)
    campo = {c: i for i, c in enumerate(resumo["campos"])}

    pe = resumo["municipios"][0]
    assert pe[0] == "2611606"
    assert pe[campo["status"]] == "p" * len(PESOS)
    assert pe[campo["flags"]] == montar_site.ACESSIVEL | montar_site.RANKING | montar_site.OFICIAL
    assert pe[campo["pos"]] == 1
    assert pe[campo["var"]] is None  # sem semana anterior
    assert resumo["municipios"][1][campo["status"]] == "w" * len(PESOS)
    assert len(evolucao) == 1

    assert set(por_uf) == {"PE", "SP"}
    assert por_uf["PE"]["2611606"]["d"][0] == "detalhe https"
    assert por_uf["PE"]["2611606"]["a"] == ["dominio_alternativo"]


def test_montar_pasta(tmp_path):
    (tmp_path / "site").mkdir()
    (tmp_path / "site" / "index.html").write_text("<!doctype html>")
    (tmp_path / "data" / "resultados").mkdir(parents=True)
    (tmp_path / "data" / "resultados" / "latest.json").write_text(json.dumps({
        "gerado_em": "2026-11-13T00:00:00+00:00", "total": 1, "resultados": [_resultado("2611606", "PE")],
    }))
    (tmp_path / "data" / "sem_site.csv").write_text("ibge,municipio,uf,dominio,lat,lon\n5200050,Abadia,GO,,-16.75,-49.44\n")

    saida = tmp_path / "_site"
    montar_site.montar(tmp_path, saida)

    assert (saida / "index.html").exists()
    assert json.loads((saida / "dados" / "resumo.json").read_text())["municipios"][0][0] == "2611606"
    assert "2611606" in json.loads((saida / "dados" / "uf" / "PE.json").read_text())
    assert json.loads((saida / "dados" / "sem_site.json").read_text()) == [["5200050", "Abadia", "GO", -16.75, -49.44]]


def test_manchete_com_dado_da_semana():
    dados = {"gerado_em": "x", "total": 10, "resultados": []}
    for i in range(10):
        r = _resultado(f"26116{i:02d}", "PE")
        # 7 de 10 sem dmarc bloqueando
        if i < 7:
            r["checks"]["dmarc"]["status"] = "warn" if i % 2 else "fail"
        dados["resultados"].append(r)
    resumo, _, _ = montar_site.resumir(dados)
    assert montar_site.manchete(resumo).startswith("7 em cada 10 prefeituras")


def test_manchete_injetada_no_html(tmp_path):
    (tmp_path / "site").mkdir()
    (tmp_path / "site" / "index.html").write_text(montar_site.PERGUNTA + montar_site.TOTAL, encoding="utf-8")
    (tmp_path / "data" / "resultados").mkdir(parents=True)
    r = _resultado("2611606", "PE", status="fail")
    (tmp_path / "data" / "resultados" / "latest.json").write_text(json.dumps({"gerado_em": "x", "total": 3633, "resultados": [r]}))
    montar_site.montar(tmp_path, tmp_path / "_site")
    html = (tmp_path / "_site" / "index.html").read_text(encoding="utf-8")
    assert "10 em cada 10" in html
    assert ">3.633<" in html


def test_variacao_de_posicao_e_historico_da_cidade():
    from farol import historico

    def semana(data, status_recife):
        resultados = [_resultado("2611606", "PE", status=status_recife), _resultado("2611700", "PE", status="warn")]
        return {"gerado_em": f"{data}T09:00:00+00:00", "total": 2, "resultados": resultados}

    # na primeira semana Recife estava atras; na segunda passou a frente
    antiga = historico.compactar(semana("2026-11-09", "fail"))
    atual = semana("2026-11-16", "pass")
    resumo, por_uf, evolucao = montar_site.resumir(atual, [antiga])
    campo = {c: i for i, c in enumerate(resumo["campos"])}
    recife = next(m for m in resumo["municipios"] if m[0] == "2611606")
    outra = next(m for m in resumo["municipios"] if m[0] == "2611700")

    assert recife[campo["pos"]] == 1 and recife[campo["var"]] == 1
    assert outra[campo["pos"]] == 2 and outra[campo["var"]] == -1
    assert resumo["anterior"] == "2026-11-09"
    assert [h[0] for h in por_uf["PE"]["2611606"]["h"]] == ["2026-11-09", "2026-11-16"]
    assert por_uf["PE"]["2611606"]["h"][0][2] == 2
    assert [e["data"] for e in evolucao] == ["2026-11-09", "2026-11-16"]


def test_cache_busting(tmp_path):
    (tmp_path / "site").mkdir()
    (tmp_path / "site" / "index.html").write_text(
        '<meta name="referrer" content="no-referrer"><link rel="preload" href="dados/resumo.json" as="fetch">'
        '<link rel="stylesheet" href="estilo.css"><script src="app.js" defer></script>', encoding="utf-8")
    (tmp_path / "site" / "app.js").write_text("console.log(1)")
    (tmp_path / "site" / "estilo.css").write_text("body{}")
    (tmp_path / "data" / "resultados").mkdir(parents=True)
    (tmp_path / "data" / "resultados" / "latest.json").write_text(json.dumps({"gerado_em": "x", "total": 1, "resultados": [_resultado("2611606", "PE")]}))
    montar_site.montar(tmp_path, tmp_path / "_site")
    html = (tmp_path / "_site" / "index.html").read_text(encoding="utf-8")
    assert '"app.js?v=' in html and '"estilo.css?v=' in html
    assert 'dados/resumo.json?v=' in html
    assert '<meta name="versao-dados"' in html


def test_varredura_nova_no_mesmo_dia_substitui_no_grafico():
    from farol import historico
    manha = {"gerado_em": "2026-11-16T09:00:00+00:00", "total": 1, "resultados": [_resultado("2611606", "PE", status="fail")]}
    tarde = {"gerado_em": "2026-11-16T18:00:00+00:00", "total": 1, "resultados": [_resultado("2611606", "PE")]}
    resumo, por_uf, evolucao = montar_site.resumir(tarde, [historico.compactar(manha)])
    assert [e["data"] for e in evolucao] == ["2026-11-16"]
    assert evolucao[0]["media"] == 100.0
    assert resumo["anterior"] is None
    assert len(por_uf["PE"]["2611606"]["h"]) == 1


def test_selo():
    svg = montar_site.selo_svg(78.4, "B")
    assert "B · 78/100" in svg and 'aria-label="farol-gov: B · 78/100"' in svg
    assert "sem nota" in montar_site.selo_svg(None, None)


def test_selos_gerados_no_build(tmp_path):
    (tmp_path / "site").mkdir()
    (tmp_path / "site" / "index.html").write_text("<!doctype html>")
    (tmp_path / "data" / "resultados").mkdir(parents=True)
    (tmp_path / "data" / "resultados" / "latest.json").write_text(json.dumps({"gerado_em": "x", "total": 1, "resultados": [_resultado("2611606", "PE")]}))
    montar_site.montar(tmp_path, tmp_path / "_site")
    assert "A · 100/100" in (tmp_path / "_site" / "selos" / "2611606.svg").read_text(encoding="utf-8")


def test_json_ld_e_sitemap(tmp_path):
    (tmp_path / "site").mkdir()
    (tmp_path / "site" / "index.html").write_text("<!doctype html><head></head>")
    (tmp_path / "data" / "resultados").mkdir(parents=True)
    dados = {"gerado_em": "2026-11-17T06:00:00+00:00", "total": 1, "resultados": [_resultado("2611606", "PE")]}
    (tmp_path / "data" / "resultados" / "latest.json").write_text(json.dumps(dados))
    montar_site.montar(tmp_path, tmp_path / "_site")

    html = (tmp_path / "_site" / "index.html").read_text(encoding="utf-8")
    inicio = html.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
    ld = json.loads(html[inicio:html.index("</script>", inicio)])
    assert ld["@type"] == "Dataset"
    assert ld["dateModified"] == "2026-11-17T06:00:00+00:00"
    assert "<lastmod>2026-11-17</lastmod>" in (tmp_path / "_site" / "sitemap.xml").read_text(encoding="utf-8")


def test_json_ld_nao_fecha_a_tag_script():
    tag = montar_site.json_ld({"total": 1, "gerado_em": "</script><script>alert(1)"})
    assert tag.count("</script>") == 1


def test_premios_no_resumo():
    dados = {"gerado_em": "2026-11-17T09:00:00+00:00", "total": 2, "resultados": [_resultado("2611606", "PE"), _resultado("2304400", "CE")]}
    resumo, _, _ = montar_site.resumir(dados, [])
    premios = resumo["premios"]
    assert premios["semanas"] == [{"s": "2026-11-16", "d": "2026-11-17", "parcial": True}]
    # empate total: as duas levam ouro
    assert premios["oficial"]["cidades"] == {"2611606": [[0, "o"]], "2304400": [[0, "o"]]}
    assert [linha[5] for linha in premios["oficial"]["hall"]] == [1, 1]
    assert "geral" not in premios


def test_detalhe_por_uf_traz_os_pontos_de_excelencia():
    r = _resultado("2611606", "PE")
    r["checks"]["dmarc"]["detalhe"] = "p=reject; com relatorios"
    _, por_uf, _ = montar_site.resumir({"gerado_em": "2026-11-17T09:00:00+00:00", "total": 1, "resultados": [r]}, [])
    x = por_uf["PE"]["2611606"]["x"]
    assert "dmarc_reject" in x and "dmarc_relatorios" in x and "tls13" not in x


def test_quem_teve_item_sem_verificar_nao_concorre():
    incompleta = _resultado("2611606", "PE")
    incompleta["checks"]["caa"]["status"] = "error"
    dados = {"gerado_em": "2026-11-17T09:00:00+00:00", "total": 2, "resultados": [incompleta, _resultado("2304400", "CE", status="warn")]}
    premios = montar_site.resumir(dados, [])[0]["premios"]
    assert "2611606" not in premios["oficial"]["cidades"]
    assert premios["oficial"]["cidades"]["2304400"] == [[0, "o"]]


def test_feed_do_podio(tmp_path):
    import xml.etree.ElementTree as ET

    dados = {"gerado_em": "2026-11-17T09:00:00+00:00", "total": 2, "resultados": [_resultado("2611606", "PE"), _resultado("2304400", "CE", status="warn")]}
    resumo, _, _ = montar_site.resumir(dados, [])
    raiz = ET.fromstring(montar_site.feed_podio(resumo))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entradas = raiz.findall("a:entry", ns)
    assert len(entradas) == 1
    assert "16/11 a 22/11/2026 (parcial)" in entradas[0].find("a:title", ns).text
    assert "Ouro: Cidade (PE)" in entradas[0].find("a:summary", ns).text


def test_seta_compara_com_a_semana_anterior_e_nao_com_a_rodada_do_mesmo_dia_da_semana():
    from farol import historico

    def snap(data, status_pe):
        r1, r2 = _resultado("2611606", "PE", status=status_pe), _resultado("2304400", "CE", status="warn")
        return historico.compactar({"gerado_em": f"{data}T09:00:00+00:00", "resultados": [r1, r2]})

    # semana passada PE era 2a; segunda-feira desta semana teve rodada ruim; a de hoje vale
    snapshots = [snap("2026-11-13", "fail"), snap("2026-11-16", "fail")]
    dados = {"gerado_em": "2026-11-17T09:00:00+00:00", "total": 2, "resultados": [_resultado("2611606", "PE"), _resultado("2304400", "CE", status="warn")]}
    resumo, _, evolucao = montar_site.resumir(dados, snapshots)
    assert resumo["anterior"] == "2026-11-13"
    assert [e["data"] for e in evolucao] == ["2026-11-13", "2026-11-17"]
    campo = {c: i for i, c in enumerate(resumo["campos"])}
    pe = next(m for m in resumo["municipios"] if m[campo["ibge"]] == "2611606")
    assert pe[campo["var"]] == 1  # de 2o pra 1o em relacao a semana passada


def test_lista_segue_a_ordem_do_desempate():
    # mesma nota: quem tem mais pontos de excelencia vem primeiro, como no podio
    a, b = _resultado("2611606", "PE"), _resultado("2304400", "CE")
    b["checks"]["dmarc"]["detalhe"] = "p=reject; com relatorios"
    resumo, _, _ = montar_site.resumir({"gerado_em": "2026-11-17T09:00:00+00:00", "total": 2, "resultados": [a, b]}, [])
    campo = {c: i for i, c in enumerate(resumo["campos"])}
    ordem = {m[campo["ibge"]]: m[campo["ord"]] for m in resumo["municipios"]}
    assert ordem == {"2304400": 1, "2611606": 2}


def test_mudancas_entre_semanas():
    checks = ["https", "hsts", "dnssec", "versao_exposta"]
    antes = {"checks": checks, "detalhes": 1, "vd": 7, "m": {"1": [3, "pfwf", 1.5], "2": [3, "pppp", 2.0]}}
    agora = {"checks": checks, "detalhes": 1, "vd": 7, "m": {"1": [3, "ppep", 2.25], "2": [3, "pppp", 2.0]}}
    # hsts melhorou; dnssec sem resposta agora nao conta; versao_exposta tem peso 0
    assert montar_site.mudancas(antes, agora, "1") == {"i": [["hsts", "f", "p"]], "x": 0.75}
    assert montar_site.mudancas(antes, agora, "2") is None
    # tabela de detalhes diferente: a diferenca de pontos e da regra, nao do site
    agora["vd"] = 8
    assert montar_site.mudancas(antes, agora, "1") == {"i": [["hsts", "f", "p"]], "x": 0.0}
