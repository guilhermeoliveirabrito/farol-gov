# Resultados

Varredura de 2026-12-02. 5439 domínios verificados, 5092 acessíveis (347 não responderam e ficaram fora da nota).

48 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 30 | 0.6% |
| B | 398 | 7.9% |
| C | 3224 | 63.9% |
| D | 1294 | 25.7% |
| F | 98 | 1.9% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 93.4% | 3.3% |
| HTTP redireciona para HTTPS | 66.8% | 0.0% |
| TLS 1.2 ou superior | 99.2% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 67.9% | 0.0% |
| HSTS (1 ano ou mais) | 27.7% | 2.1% |
| Headers de segurança | 31.7% | 19.3% |
| Sem conteúdo misto | 92.0% | 3.5% |
| Cookies com Secure e HttpOnly | 66.6% | 4.7% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 66.2% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.4% | 0.0% |
| SPF | 87.9% | 7.8% |
| DMARC bloqueando e-mail falso | 29.4% | 36.8% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.2% |
| Privacidade (LGPD) na página inicial | 28.5% | 59.0% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.4 | 73 |
| 2 | AC | 70.3 | 22 |
| 3 | PA | 67.7 | 126 |
| 4 | CE | 66.1 | 181 |
| 5 | RR | 66.0 | 13 |
| 6 | AP | 65.5 | 14 |
| 7 | GO | 65.3 | 233 |
| 8 | PR | 64.0 | 298 |
| 9 | RO | 62.9 | 42 |
| 10 | BA | 61.6 | 411 |
| 11 | AM | 60.8 | 56 |
| 12 | RN | 60.2 | 165 |
| 13 | ES | 59.7 | 70 |
| 14 | RJ | 59.5 | 88 |
| 15 | PE | 59.0 | 181 |
| 16 | MA | 58.4 | 200 |
| 17 | AL | 57.8 | 100 |
| 18 | SP | 57.7 | 632 |
| 19 | TO | 57.7 | 121 |
| 20 | MS | 57.3 | 76 |
| 21 | MT | 56.8 | 141 |
| 22 | RS | 56.8 | 429 |
| 23 | MG | 56.1 | 846 |
| 24 | SC | 54.9 | 138 |
| 25 | PI | 54.5 | 171 |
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
| https | 389 | timeout |
| redirect | 337 | timeout |
| tls | 389 | timeout |
| tls_antigo | 390 | timeout |
| hsts | 14 | dominio nao resolve |
| headers | 376 | timeout |
| conteudo_misto | 411 | timeout |
| cookies | 376 | timeout |
| security_txt | 33 | timeout |
| versao_exposta | 376 | timeout |
| dnssec | 40 | LifetimeTimeout |
| caa | 6 | NoNameservers |
| spf | 7 | NoNameservers |
| dmarc | 7 | NoNameservers |
| email_tls | 7 | NoNameservers |
| privacidade | 435 | timeout |

Comparação com a varredura de 2026-11-30: 4821 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Santana | AP | 4716º → 887º | ↑ 3829 |
| Alto Alegre do Maranhão | MA | 4794º → 1859º | ↑ 2935 |
| Governador Archer | MA | 4794º → 1859º | ↑ 2935 |
| Conceição da Feira | BA | 3563º → 1638º | ↑ 1925 |
| Meridiano | SP | 3367º → 1734º | ↑ 1633 |
| Birigui | SP | 4862º → 3274º | ↑ 1588 |
| Sairé | PE | 3413º → 1915º | ↑ 1498 |
| Lagoa Grande | PE | 3407º → 1918º | ↑ 1489 |
| São Benedito do Sul | PE | 3438º → 1963º | ↑ 1475 |
| Varzelândia | MG | 3502º → 2100º | ↑ 1402 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Ipê | RS | 847º → 4947º | ↓ 4100 |
| Naque | MG | 3129º → 4846º | ↓ 1717 |
| Mesquita | RJ | 2237º → 3846º | ↓ 1609 |
| Morada Nova de Minas | MG | 2616º → 3928º | ↓ 1312 |
| Pingo-d'Água | MG | 2616º → 3928º | ↓ 1312 |
| Santana do Riacho | MG | 2616º → 3928º | ↓ 1312 |
| Caeté | MG | 2699º → 4008º | ↓ 1309 |
| Joanésia | MG | 2699º → 4008º | ↓ 1309 |
| Felixlândia | MG | 2699º → 3915º | ↓ 1216 |
| Senador Cortes | MG | 2699º → 3915º | ↓ 1216 |
