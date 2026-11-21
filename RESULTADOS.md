# Resultados

Varredura de 2026-11-21. 5442 domínios verificados, 5059 acessíveis (383 não responderam e ficaram fora da nota).

53 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 29 | 0.6% |
| B | 389 | 7.8% |
| C | 3208 | 64.1% |
| D | 1281 | 25.6% |
| F | 99 | 2.0% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 96.2% | 0.7% |
| HTTP redireciona para HTTPS | 66.6% | 0.0% |
| TLS 1.2 ou superior | 99.4% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 68.2% | 0.0% |
| HSTS (1 ano ou mais) | 27.3% | 2.2% |
| Headers de segurança | 31.5% | 19.2% |
| Sem conteúdo misto | 92.2% | 3.5% |
| Cookies com Secure e HttpOnly | 67.1% | 4.7% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 65.8% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.4% | 0.0% |
| SPF | 87.7% | 7.9% |
| DMARC bloqueando e-mail falso | 28.9% | 36.9% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.3% |
| Privacidade (LGPD) na página inicial | 28.5% | 59.1% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.2 | 73 |
| 2 | AC | 70.3 | 22 |
| 3 | PA | 67.5 | 126 |
| 4 | CE | 67.5 | 181 |
| 5 | RR | 66.0 | 13 |
| 6 | GO | 65.2 | 232 |
| 7 | AP | 65.0 | 14 |
| 8 | PR | 64.0 | 298 |
| 9 | RO | 63.0 | 42 |
| 10 | BA | 61.2 | 407 |
| 11 | AM | 60.6 | 55 |
| 12 | RN | 60.4 | 165 |
| 13 | ES | 60.0 | 70 |
| 14 | RJ | 59.6 | 88 |
| 15 | MA | 59.6 | 200 |
| 16 | PE | 59.0 | 181 |
| 17 | TO | 57.8 | 122 |
| 18 | MS | 57.7 | 76 |
| 19 | SP | 57.5 | 630 |
| 20 | AL | 57.4 | 100 |
| 21 | MT | 56.7 | 141 |
| 22 | RS | 56.6 | 429 |
| 23 | MG | 56.5 | 845 |
| 24 | SC | 55.5 | 99 |
| 25 | PI | 55.2 | 180 |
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
| Nossa Senhora das Dores | SE | `www.nossasenhoradasdores.se.gov.br` | 90.0 (A) |
| Pacatuba | SE | `www.pacatuba.se.gov.br` | 90.0 (A) |
| Pedrinhas | SE | `www.pedrinhas.se.gov.br` | 90.0 (A) |
| Poço Verde | SE | `www.pocoverde.se.gov.br` | 90.0 (A) |
| Propriá | SE | `www.propria.se.gov.br` | 90.0 (A) |
| Rio Formoso | PE | `www.rioformoso.pe.gov.br` | 90.0 (A) |

## Qualidade da coleta

| Item | Erros | Motivo mais comum |
|---|---|---|
| https | 424 | timeout |
| redirect | 377 | timeout |
| tls | 424 | timeout |
| tls_antigo | 425 | timeout |
| hsts | 15 | dominio nao resolve |
| headers | 422 | timeout |
| conteudo_misto | 455 | timeout |
| cookies | 422 | timeout |
| security_txt | 27 | dominio nao resolve |
| versao_exposta | 422 | timeout |
| dnssec | 24 | dominio nao resolve |
| caa | 9 | NoNameservers |
| spf | 9 | NoNameservers |
| dmarc | 9 | NoNameservers |
| email_tls | 9 | NoNameservers |
| privacidade | 464 | timeout |

Comparação com a varredura de 2026-11-20: 4856 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Conceição do Coité | BA | 4421º → 814º | ↑ 3607 |
| Lagoa do Barro do Piauí | PI | 4203º → 2061º | ↑ 2142 |
| Macapá | AP | 2271º → 574º | ↑ 1697 |
| Augusto Corrêa | PA | 3350º → 1902º | ↑ 1448 |
| Canudos | BA | 4552º → 3148º | ↑ 1404 |
| Laje | BA | 4552º → 3148º | ↑ 1404 |
| Marituba | PA | 3500º → 2242º | ↑ 1258 |
| Ulianópolis | PA | 4244º → 3017º | ↑ 1227 |
| Breves | PA | 4255º → 3058º | ↑ 1197 |
| Monte Santo | BA | 4284º → 3148º | ↑ 1136 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Timon | MA | 78º → 2398º | ↓ 2320 |
| Lajes Pintadas | RN | 2417º → 4733º | ↓ 2316 |
| Meridiano | SP | 1638º → 3362º | ↓ 1724 |
| Granito | PE | 2957º → 4435º | ↓ 1478 |
| Uruana de Minas | MG | 3579º → 4922º | ↓ 1343 |
| Ibirité | MG | 1802º → 3122º | ↓ 1320 |
| Viçosa | MG | 1324º → 2617º | ↓ 1293 |
| Unistalda | RS | 3481º → 4702º | ↓ 1221 |
| Amapá | AP | 1287º → 2487º | ↓ 1200 |
| Conceição da Feira | BA | 2920º → 4114º | ↓ 1194 |
