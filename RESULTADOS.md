# Resultados

Varredura de 2026-12-02. 5434 domínios verificados, 5009 acessíveis (425 não responderam e ficaram fora da nota).

70 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 30 | 0.6% |
| B | 395 | 8.0% |
| C | 3193 | 64.6% |
| D | 1223 | 24.8% |
| F | 98 | 2.0% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 94.4% | 3.4% |
| HTTP redireciona para HTTPS | 66.2% | 0.0% |
| TLS 1.2 ou superior | 99.3% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 67.8% | 0.0% |
| HSTS (1 ano ou mais) | 27.9% | 2.2% |
| Headers de segurança | 32.4% | 17.8% |
| Sem conteúdo misto | 91.3% | 3.6% |
| Cookies com Secure e HttpOnly | 67.7% | 4.8% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 64.9% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.7% | 0.0% |
| SPF | 87.8% | 7.8% |
| DMARC bloqueando e-mail falso | 28.7% | 37.3% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.2% |
| Privacidade (LGPD) na página inicial | 29.2% | 57.8% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.4 | 73 |
| 2 | AC | 70.3 | 22 |
| 3 | PA | 67.7 | 126 |
| 4 | CE | 66.2 | 181 |
| 5 | RR | 66.0 | 13 |
| 6 | AP | 65.6 | 13 |
| 7 | GO | 65.3 | 233 |
| 8 | PR | 64.1 | 289 |
| 9 | RO | 62.9 | 42 |
| 10 | BA | 61.6 | 411 |
| 11 | AM | 60.8 | 56 |
| 12 | RN | 60.2 | 165 |
| 13 | ES | 59.7 | 70 |
| 14 | RJ | 59.5 | 88 |
| 15 | PE | 59.0 | 181 |
| 16 | MA | 58.4 | 200 |
| 17 | TO | 57.8 | 121 |
| 18 | AL | 57.8 | 100 |
| 19 | SP | 57.7 | 630 |
| 20 | SC | 57.3 | 74 |
| 21 | RS | 57.2 | 415 |
| 22 | MS | 56.9 | 76 |
| 23 | MT | 56.8 | 141 |
| 24 | MG | 56.1 | 846 |
| 25 | PI | 54.8 | 156 |
| 26 | PB | 53.0 | 217 |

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
| https | 487 | timeout |
| redirect | 421 | timeout |
| tls | 487 | timeout |
| tls_antigo | 488 | timeout |
| hsts | 14 | dominio nao resolve |
| headers | 507 | timeout |
| conteudo_misto | 543 | timeout |
| cookies | 507 | timeout |
| security_txt | 42 | timeout |
| versao_exposta | 507 | timeout |
| dnssec | 43 | LifetimeTimeout |
| caa | 7 | NoNameservers |
| spf | 8 | NoNameservers |
| dmarc | 9 | NoNameservers |
| email_tls | 8 | NoNameservers |
| privacidade | 560 | timeout |

Comparação com a varredura de 2026-12-01: 4753 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Cruzeiro do Sul | RS | 3150º → 2451º | ↑ 699 |
| Naque | MG | 4846º → 4151º | ↑ 695 |
| Santa Fé do Araguaia | TO | 4798º → 4202º | ↑ 596 |
| Santa Maria do Tocantins | TO | 4798º → 4202º | ↑ 596 |
| Santana | BA | 1735º → 1341º | ↑ 394 |
| Lajes | RN | 4623º → 4285º | ↑ 338 |
| Filadélfia | TO | 4860º → 4572º | ↑ 288 |
| Marechal Deodoro | AL | 1667º → 1483º | ↑ 184 |
| Belo Horizonte | MG | 4710º → 4535º | ↑ 175 |
| Orobó | PE | 3244º → 3109º | ↑ 135 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Cruzília | MG | 1932º → 3485º | ↓ 1553 |
| Porto Murtinho | MS | 4004º → 4820º | ↓ 816 |
| Três Marias | MG | 3638º → 4318º | ↓ 680 |
| Maravilha | AL | 3591º → 4238º | ↓ 647 |
| São Paulo | SP | 141º → 686º | ↓ 545 |
| Amparo | PB | 4252º → 4674º | ↓ 422 |
| Senador Firmino | MG | 3814º → 4218º | ↓ 404 |
| Visconde do Rio Branco | MG | 2236º → 2617º | ↓ 381 |
| Pedra do Anta | MG | 3225º → 3570º | ↓ 345 |
| Tabuleiro | MG | 4427º → 4706º | ↓ 279 |
