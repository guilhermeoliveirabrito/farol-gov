# Resultados

Varredura de 2026-12-01. 5444 domínios verificados, 5050 acessíveis (394 não responderam e ficaram fora da nota).

52 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 30 | 0.6% |
| B | 397 | 7.9% |
| C | 3209 | 64.2% |
| D | 1272 | 25.5% |
| F | 90 | 1.8% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 94.9% | 2.1% |
| HTTP redireciona para HTTPS | 66.7% | 0.0% |
| TLS 1.2 ou superior | 99.5% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 68.5% | 0.0% |
| HSTS (1 ano ou mais) | 28.0% | 2.1% |
| Headers de segurança | 32.0% | 19.5% |
| Sem conteúdo misto | 92.3% | 3.4% |
| Cookies com Secure e HttpOnly | 67.0% | 4.7% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 65.9% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.7% | 0.0% |
| SPF | 87.9% | 7.8% |
| DMARC bloqueando e-mail falso | 28.9% | 37.2% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.2% |
| Privacidade (LGPD) na página inicial | 28.9% | 58.7% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.4 | 73 |
| 2 | AC | 70.3 | 22 |
| 3 | PA | 67.7 | 126 |
| 4 | CE | 66.1 | 181 |
| 5 | RR | 66.0 | 13 |
| 6 | GO | 65.2 | 232 |
| 7 | AP | 65.0 | 14 |
| 8 | PR | 63.9 | 299 |
| 9 | RO | 62.9 | 42 |
| 10 | BA | 61.6 | 411 |
| 11 | AM | 60.8 | 56 |
| 12 | ES | 60.3 | 70 |
| 13 | RN | 60.1 | 165 |
| 14 | RJ | 59.8 | 89 |
| 15 | PE | 59.0 | 181 |
| 16 | MA | 58.4 | 200 |
| 17 | AL | 57.9 | 100 |
| 18 | SP | 57.7 | 632 |
| 19 | TO | 57.7 | 121 |
| 20 | MS | 57.3 | 76 |
| 21 | MT | 56.8 | 141 |
| 22 | RS | 56.8 | 429 |
| 23 | MG | 56.6 | 846 |
| 24 | SC | 56.2 | 98 |
| 25 | PI | 55.2 | 164 |
| 26 | PB | 53.1 | 217 |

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
| https | 420 | timeout |
| redirect | 378 | timeout |
| tls | 420 | timeout |
| tls_antigo | 421 | timeout |
| hsts | 15 | dominio nao resolve |
| headers | 433 | timeout |
| conteudo_misto | 467 | timeout |
| cookies | 433 | timeout |
| security_txt | 26 | dominio nao resolve |
| versao_exposta | 433 | timeout |
| dnssec | 22 | dominio nao resolve |
| caa | 6 | NoNameservers |
| spf | 7 | NoNameservers |
| dmarc | 7 | NoNameservers |
| email_tls | 7 | NoNameservers |
| privacidade | 475 | timeout |

Comparação com a varredura de 2026-11-30: 4809 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Santana | AP | 4716º → 894º | ↑ 3822 |
| Alto Alegre do Maranhão | MA | 4794º → 1960º | ↑ 2834 |
| Governador Archer | MA | 4794º → 1960º | ↑ 2834 |
| Conceição da Feira | BA | 3563º → 1645º | ↑ 1918 |
| Meridiano | SP | 3367º → 1650º | ↑ 1717 |
| Birigui | SP | 4862º → 3219º | ↑ 1643 |
| Sairé | PE | 3413º → 2064º | ↑ 1349 |
| Lagoa Grande | PE | 3407º → 2062º | ↑ 1345 |
| São Benedito do Sul | PE | 3438º → 2102º | ↑ 1336 |
| Varzelândia | MG | 3502º → 2192º | ↑ 1310 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Ipê | RS | 847º → 4922º | ↓ 4075 |
| Mesquita | RJ | 2237º → 3878º | ↓ 1641 |
| Lajedo | PE | 781º → 2052º | ↓ 1271 |
| Parnamirim | PE | 786º → 2052º | ↓ 1266 |
| Naque | MG | 3129º → 4390º | ↓ 1261 |
| Machados | PE | 843º → 2064º | ↓ 1221 |
| Apodi | RN | 427º → 1130º | ↓ 703 |
| Jaboatão dos Guararapes | PE | 417º → 1037º | ↓ 620 |
| Porto Calvo | AL | 3961º → 4569º | ↓ 608 |
| Camaquã | RS | 4230º → 4792º | ↓ 562 |
