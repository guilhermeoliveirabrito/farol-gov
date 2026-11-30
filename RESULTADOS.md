# Resultados

Varredura de 2026-11-30. 5444 domínios verificados, 5028 acessíveis (416 não responderam e ficaram fora da nota).

23 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 29 | 0.6% |
| B | 392 | 7.8% |
| C | 3215 | 64.2% |
| D | 1266 | 25.3% |
| F | 103 | 2.1% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 94.7% | 2.1% |
| HTTP redireciona para HTTPS | 66.7% | 0.0% |
| TLS 1.2 ou superior | 99.3% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 68.4% | 0.0% |
| HSTS (1 ano ou mais) | 27.8% | 2.1% |
| Headers de segurança | 31.9% | 19.5% |
| Sem conteúdo misto | 91.2% | 3.4% |
| Cookies com Secure e HttpOnly | 67.0% | 4.7% |
| security.txt | 0.4% | 0.0% |
| Não mostra a versão do software | 66.0% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.6% | 0.0% |
| SPF | 87.7% | 7.9% |
| DMARC bloqueando e-mail falso | 28.9% | 37.1% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.2% |
| Privacidade (LGPD) na página inicial | 28.8% | 57.9% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.3 | 73 |
| 2 | AC | 70.3 | 22 |
| 3 | PA | 67.7 | 126 |
| 4 | CE | 66.1 | 181 |
| 5 | RR | 66.0 | 13 |
| 6 | GO | 65.2 | 232 |
| 7 | PR | 63.9 | 298 |
| 8 | RO | 62.9 | 42 |
| 9 | AP | 62.5 | 14 |
| 10 | BA | 61.4 | 411 |
| 11 | AM | 60.8 | 56 |
| 12 | ES | 60.3 | 69 |
| 13 | RN | 60.2 | 165 |
| 14 | RJ | 59.6 | 88 |
| 15 | PE | 59.0 | 181 |
| 16 | MA | 58.1 | 200 |
| 17 | AL | 58.0 | 100 |
| 18 | TO | 57.7 | 121 |
| 19 | SP | 57.5 | 632 |
| 20 | RS | 56.9 | 429 |
| 21 | MS | 56.9 | 76 |
| 22 | MT | 56.8 | 140 |
| 23 | MG | 56.5 | 845 |
| 24 | SC | 56.2 | 98 |
| 25 | PI | 55.2 | 176 |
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
| Nossa Senhora das Dores | SE | `www.nossasenhoradasdores.se.gov.br` | 90.0 (A) |
| Pacatuba | SE | `www.pacatuba.se.gov.br` | 90.0 (A) |
| Pedrinhas | SE | `www.pedrinhas.se.gov.br` | 90.0 (A) |
| Poço Verde | SE | `www.pocoverde.se.gov.br` | 90.0 (A) |
| Propriá | SE | `www.propria.se.gov.br` | 90.0 (A) |
| Rio Formoso | PE | `www.rioformoso.pe.gov.br` | 90.0 (A) |

## Qualidade da coleta

| Item | Erros | Motivo mais comum |
|---|---|---|
| https | 427 | timeout |
| redirect | 412 | timeout |
| tls | 427 | timeout |
| tls_antigo | 427 | timeout |
| hsts | 15 | dominio nao resolve |
| headers | 425 | timeout |
| conteudo_misto | 522 | timeout |
| cookies | 425 | timeout |
| security_txt | 25 | dominio nao resolve |
| versao_exposta | 425 | timeout |
| dnssec | 22 | dominio nao resolve |
| caa | 6 | NoNameservers |
| spf | 7 | NoNameservers |
| dmarc | 7 | NoNameservers |
| email_tls | 7 | NoNameservers |
| privacidade | 530 | timeout |

Comparação com a varredura de 2026-11-23: 4748 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Ipê | RS | 4908º → 847º | ↑ 4061 |
| Águas de Santa Bárbara | SP | 4177º → 311º | ↑ 3866 |
| Santa Rosa | RS | 4636º → 1196º | ↑ 3440 |
| Corguinho | MS | 3968º → 777º | ↑ 3191 |
| Diamante do Norte | PR | 4321º → 1140º | ↑ 3181 |
| Beruri | AM | 4189º → 1051º | ↑ 3138 |
| Minduri | MG | 4794º → 1764º | ↑ 3030 |
| Cristópolis | BA | 4104º → 1147º | ↑ 2957 |
| Camacan | BA | 4138º → 1213º | ↑ 2925 |
| São Gabriel | BA | 4138º → 1213º | ↑ 2925 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Santana | AP | 964º → 4716º | ↓ 3752 |
| Alto Alegre do Maranhão | MA | 1981º → 4794º | ↓ 2813 |
| Governador Archer | MA | 1981º → 4794º | ↓ 2813 |
| Sete Lagoas | MG | 1447º → 3875º | ↓ 2428 |
| Ubá | MG | 2320º → 4322º | ↓ 2002 |
| Itabira | MG | 627º → 2620º | ↓ 1993 |
| Barão | RS | 2436º → 4283º | ↓ 1847 |
| Cachoeirinha | PE | 1239º → 2996º | ↓ 1757 |
| Santa Maria de Jetibá | ES | 1331º → 2777º | ↓ 1446 |
| Varjota | CE | 1620º → 2989º | ↓ 1369 |
