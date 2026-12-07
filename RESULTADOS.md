# Resultados

Varredura de 2026-12-07. 5445 domínios verificados, 5110 acessíveis (335 não responderam e ficaram fora da nota).

34 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 30 | 0.6% |
| B | 399 | 7.9% |
| C | 3252 | 64.1% |
| D | 1300 | 25.6% |
| F | 95 | 1.9% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 95.1% | 1.5% |
| HTTP redireciona para HTTPS | 67.1% | 0.0% |
| TLS 1.2 ou superior | 99.4% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 67.8% | 0.0% |
| HSTS (1 ano ou mais) | 27.5% | 2.1% |
| Headers de segurança | 31.8% | 19.1% |
| Sem conteúdo misto | 91.9% | 3.6% |
| Cookies com Secure e HttpOnly | 66.4% | 4.7% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 66.2% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.3% | 0.0% |
| SPF | 87.2% | 7.7% |
| DMARC bloqueando e-mail falso | 29.4% | 36.9% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.3% |
| Privacidade (LGPD) na página inicial | 28.5% | 59.0% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.4 | 73 |
| 2 | AC | 69.9 | 21 |
| 3 | PA | 67.9 | 125 |
| 4 | CE | 67.6 | 181 |
| 5 | RR | 65.4 | 14 |
| 6 | GO | 65.3 | 233 |
| 7 | AP | 65.0 | 14 |
| 8 | PR | 64.0 | 299 |
| 9 | RO | 62.8 | 42 |
| 10 | BA | 61.6 | 411 |
| 11 | AM | 61.1 | 55 |
| 12 | RN | 60.5 | 165 |
| 13 | ES | 60.0 | 70 |
| 14 | RJ | 59.7 | 87 |
| 15 | PE | 59.1 | 181 |
| 16 | MA | 58.1 | 200 |
| 17 | AL | 58.0 | 100 |
| 18 | SP | 57.7 | 631 |
| 19 | TO | 57.7 | 121 |
| 20 | MS | 57.3 | 76 |
| 21 | RS | 56.8 | 435 |
| 22 | SC | 56.8 | 151 |
| 23 | MT | 56.7 | 141 |
| 24 | MG | 56.1 | 845 |
| 25 | PI | 54.8 | 188 |
| 26 | PB | 52.7 | 217 |

## Top 20 municípios

| Município | UF | Domínio | Nota |
|---|---|---|---|
| Amparo do São Francisco | SE | `amparodosaofrancisco.se.gov.br` | 90.0 (A) |
| Aquidabã | SE | `www.aquidaba.se.gov.br` | 90.0 (A) |
| Barra dos Coqueiros | SE | `www.barradoscoqueiros.se.gov.br` | 90.0 (A) |
| Campo do Brito | SE | `www.campodobrito.se.gov.br` | 90.0 (A) |
| Canhoba | SE | `www.canhoba.se.gov.br` | 90.0 (A) |
| Capela | SE | `www.capela.se.gov.br` | 90.0 (A) |
| Divina Pastora | SE | `www.divinapastora.se.gov.br` | 90.0 (A) |
| Flexeiras | AL | `www.flexeiras.al.gov.br` | 90.0 (A) |
| Frei Paulo | SE | `www.freipaulo.se.gov.br` | 90.0 (A) |
| Itabaianinha | SE | `www.itabaianinha.se.gov.br` | 90.0 (A) |
| Lagarto | SE | `www.lagarto.se.gov.br` | 90.0 (A) |
| Macambira | SE | `www.macambira.se.gov.br` | 90.0 (A) |
| Maruim | SE | `www.maruim.se.gov.br` | 90.0 (A) |
| Muribeca | SE | `www.muribeca.se.gov.br` | 90.0 (A) |
| Neópolis | SE | `www.neopolis.se.gov.br` | 90.0 (A) |
| Nossa Senhora das Dores | SE | `www.nossasenhoradasdores.se.gov.br` | 90.0 (A) |
| Pacatuba | SE | `www.pacatuba.se.gov.br` | 90.0 (A) |
| Pedrinhas | SE | `www.pedrinhas.se.gov.br` | 90.0 (A) |
| Poço Verde | SE | `www.pocoverde.se.gov.br` | 90.0 (A) |
| Propriá | SE | `www.propria.se.gov.br` | 90.0 (A) |

## Qualidade da coleta

| Item | Erros | Motivo mais comum |
|---|---|---|
| https | 354 | timeout |
| redirect | 328 | timeout |
| tls | 354 | timeout |
| tls_antigo | 354 | timeout |
| hsts | 14 | dominio nao resolve |
| headers | 363 | timeout |
| conteudo_misto | 406 | timeout |
| cookies | 363 | timeout |
| security_txt | 30 | dominio nao resolve |
| versao_exposta | 363 | timeout |
| dnssec | 33 | dominio nao resolve |
| caa | 9 | NoNameservers |
| spf | 10 | NoNameservers |
| dmarc | 10 | NoNameservers |
| email_tls | 10 | NoNameservers |
| privacidade | 412 | timeout |

Comparação com a varredura de 2026-12-02: 4748 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Barracão | RS | 3908º → 1066º | ↑ 2842 |
| Centralina | MG | 3860º → 1413º | ↑ 2447 |
| Santa Tereza do Oeste | PR | 3212º → 924º | ↑ 2288 |
| Bela Vista de Minas | MG | 2453º → 380º | ↑ 2073 |
| Rio Pomba | MG | 2453º → 380º | ↑ 2073 |
| Muniz Freire | ES | 2453º → 380º | ↑ 2073 |
| Cajuri | MG | 2453º → 385º | ↑ 2068 |
| Sigefredo Pacheco | PI | 3795º → 1742º | ↑ 2053 |
| Ponte Nova | MG | 3593º → 1975º | ↑ 1618 |
| Cruzília | MG | 3485º → 2013º | ↑ 1472 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Araguainha | MT | 2026º → 4913º | ↓ 2887 |
| Borda da Mata | MG | 2424º → 4971º | ↓ 2547 |
| Pimenteiras | PI | 2693º → 4886º | ↓ 2193 |
| Capitão Leônidas Marques | PR | 1410º → 3586º | ↓ 2176 |
| Meridiano | SP | 1699º → 3564º | ↓ 1865 |
| Campina Grande | PB | 1373º → 2988º | ↓ 1615 |
| Nova Petrópolis | RS | 2405º → 3766º | ↓ 1361 |
| Rorainópolis | RR | 1179º → 2404º | ↓ 1225 |
| Bambuí | MG | 2548º → 3699º | ↓ 1151 |
| São Francisco de Paula | RS | 1941º → 3074º | ↓ 1133 |
