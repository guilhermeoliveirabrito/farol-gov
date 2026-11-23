# Resultados

Varredura de 2026-11-23. 5444 domínios verificados, 5039 acessíveis (405 não responderam e ficaram fora da nota).

46 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 30 | 0.6% |
| B | 389 | 7.8% |
| C | 3198 | 64.0% |
| D | 1284 | 25.7% |
| F | 92 | 1.8% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 96.3% | 0.7% |
| HTTP redireciona para HTTPS | 66.9% | 0.0% |
| TLS 1.2 ou superior | 99.5% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 68.6% | 0.0% |
| HSTS (1 ano ou mais) | 27.5% | 2.2% |
| Headers de segurança | 31.9% | 19.0% |
| Sem conteúdo misto | 92.0% | 3.4% |
| Cookies com Secure e HttpOnly | 66.8% | 4.7% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 65.3% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.2% | 0.0% |
| SPF | 87.8% | 7.9% |
| DMARC bloqueando e-mail falso | 28.7% | 37.0% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.3% |
| Privacidade (LGPD) na página inicial | 28.7% | 58.4% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.3 | 73 |
| 2 | AC | 70.3 | 22 |
| 3 | PA | 67.7 | 126 |
| 4 | CE | 67.5 | 181 |
| 5 | RR | 66.0 | 13 |
| 6 | GO | 65.2 | 232 |
| 7 | AP | 65.0 | 14 |
| 8 | PR | 64.0 | 296 |
| 9 | RO | 62.7 | 42 |
| 10 | BA | 60.9 | 410 |
| 11 | AM | 60.8 | 55 |
| 12 | RN | 60.4 | 165 |
| 13 | ES | 59.9 | 70 |
| 14 | RJ | 59.8 | 89 |
| 15 | MA | 59.5 | 200 |
| 16 | PE | 59.0 | 180 |
| 17 | TO | 57.9 | 105 |
| 18 | SC | 57.7 | 87 |
| 19 | SP | 57.5 | 630 |
| 20 | AL | 57.4 | 100 |
| 21 | MS | 57.0 | 76 |
| 22 | MT | 56.9 | 141 |
| 23 | RS | 56.7 | 438 |
| 24 | MG | 56.7 | 844 |
| 25 | PI | 55.2 | 187 |
| 26 | PB | 52.9 | 217 |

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
| https | 227 | timeout |
| redirect | 195 | timeout |
| tls | 227 | timeout |
| tls_antigo | 227 | timeout |
| hsts | 15 | dominio nao resolve |
| headers | 449 | timeout |
| conteudo_misto | 492 | timeout |
| cookies | 449 | timeout |
| security_txt | 32 | timeout |
| versao_exposta | 449 | timeout |
| dnssec | 22 | dominio nao resolve |
| caa | 7 | NoNameservers |
| spf | 7 | NoNameservers |
| dmarc | 7 | NoNameservers |
| email_tls | 7 | NoNameservers |
| privacidade | 492 | timeout |

Comparação com a varredura de 2026-11-21: 4765 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Marabá | PA | 3998º → 1046º | ↑ 2952 |
| Araguainha | MT | 4859º → 2173º | ↑ 2686 |
| Mesquita | RJ | 3944º → 2225º | ↑ 1719 |
| Monteiro Lobato | SP | 4689º → 2970º | ↑ 1719 |
| Uruana de Minas | MG | 4922º → 3523º | ↑ 1399 |
| Santa Cruz do Sul | RS | 2948º → 1585º | ↑ 1363 |
| Luzilândia | PI | 3494º → 2145º | ↑ 1349 |
| Ibirité | MG | 3122º → 1820º | ↑ 1302 |
| Sananduva | RS | 3614º → 2326º | ↑ 1288 |
| Ipixuna | AM | 3289º → 2025º | ↑ 1264 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Conceição do Coité | BA | 814º → 4358º | ↓ 3544 |
| Bandeirantes | MS | 1024º → 4209º | ↓ 3185 |
| Diamante do Norte | PR | 1229º → 4321º | ↓ 3092 |
| Sonora | MS | 1051º → 3579º | ↓ 2528 |
| Ponta Porã | MS | 1623º → 4129º | ↓ 2506 |
| Pedras de Fogo | PB | 1803º → 4203º | ↓ 2400 |
| Arujá | SP | 2012º → 3886º | ↓ 1874 |
| Capivari do Sul | RS | 3292º → 4697º | ↓ 1405 |
| Canudos | BA | 3148º → 4548º | ↓ 1400 |
| Laje | BA | 3148º → 4548º | ↓ 1400 |
