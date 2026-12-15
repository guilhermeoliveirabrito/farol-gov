# Resultados

Varredura de 2026-12-15. 5432 domínios verificados, 5082 acessíveis (350 não responderam e ficaram fora da nota).

66 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 30 | 0.6% |
| B | 405 | 8.1% |
| C | 3188 | 63.6% |
| D | 1283 | 25.6% |
| F | 110 | 2.2% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 95.8% | 0.4% |
| HTTP redireciona para HTTPS | 65.8% | 0.0% |
| TLS 1.2 ou superior | 98.6% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 67.8% | 0.0% |
| HSTS (1 ano ou mais) | 27.6% | 2.1% |
| Headers de segurança | 32.6% | 19.4% |
| Sem conteúdo misto | 92.0% | 3.4% |
| Cookies com Secure e HttpOnly | 67.6% | 4.8% |
| security.txt | 0.5% | 0.0% |
| Não mostra a versão do software | 66.3% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 25.3% | 0.0% |
| SPF | 87.2% | 7.7% |
| DMARC bloqueando e-mail falso | 29.4% | 37.1% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.3% |
| Privacidade (LGPD) na página inicial | 28.9% | 58.8% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.4 | 73 |
| 2 | AC | 69.9 | 21 |
| 3 | CE | 67.8 | 180 |
| 4 | PA | 67.8 | 126 |
| 5 | RR | 65.7 | 14 |
| 6 | GO | 65.4 | 233 |
| 7 | AP | 65.0 | 14 |
| 8 | PR | 64.1 | 298 |
| 9 | RO | 62.6 | 42 |
| 10 | BA | 61.9 | 409 |
| 11 | AM | 60.9 | 56 |
| 12 | ES | 60.7 | 70 |
| 13 | MA | 59.4 | 198 |
| 14 | RJ | 59.3 | 87 |
| 15 | PE | 59.1 | 181 |
| 16 | TO | 58.5 | 122 |
| 17 | AL | 58.0 | 100 |
| 18 | SP | 57.8 | 631 |
| 19 | RS | 57.0 | 435 |
| 20 | MT | 56.8 | 141 |
| 21 | MS | 56.7 | 76 |
| 22 | MG | 56.7 | 846 |
| 23 | PI | 55.3 | 176 |
| 24 | RN | 54.2 | 147 |
| 25 | SC | 52.8 | 123 |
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
| https | 416 | timeout |
| redirect | 339 | timeout |
| tls | 416 | timeout |
| tls_antigo | 420 | timeout |
| hsts | 14 | dominio nao resolve |
| headers | 396 | timeout |
| conteudo_misto | 441 | timeout |
| cookies | 396 | timeout |
| security_txt | 33 | dominio nao resolve |
| versao_exposta | 396 | timeout |
| dnssec | 40 | LifetimeTimeout |
| caa | 7 | NoNameservers |
| spf | 7 | NoNameservers |
| dmarc | 7 | NoNameservers |
| email_tls | 7 | NoNameservers |
| privacidade | 476 | timeout |

Comparação com a varredura de 2026-12-07: 4720 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Cônego Marinho | MG | 4498º → 1020º | ↑ 3478 |
| Porto Grande | AP | 4725º → 1386º | ↑ 3339 |
| Wagner | BA | 4118º → 1014º | ↑ 3104 |
| São José do Vale do Rio Preto | RJ | 4129º → 1445º | ↑ 2684 |
| Porto Seguro | BA | 4736º → 2097º | ↑ 2639 |
| Santa Margarida do Sul | RS | 3631º → 1115º | ↑ 2516 |
| Nova Ramada | RS | 3653º → 1145º | ↑ 2508 |
| Augusto Pestana | RS | 3822º → 1418º | ↑ 2404 |
| Boa Vista do Cadeado | RS | 3822º → 1418º | ↑ 2404 |
| Jóia | RS | 3886º → 1489º | ↑ 2397 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Viçosa | RN | 265º → 4771º | ↓ 4506 |
| Riacho da Cruz | RN | 265º → 4661º | ↓ 4396 |
| Riacho de Santana | RN | 265º → 4661º | ↓ 4396 |
| Luís Gomes | RN | 99º → 4385º | ↓ 4286 |
| Espírito Santo | RN | 197º → 4478º | ↓ 4281 |
| Passa-e-Fica | RN | 481º → 4734º | ↓ 4253 |
| Porto do Mangue | RN | 632º → 4765º | ↓ 4133 |
| Carnaubais | RN | 660º → 4774º | ↓ 4114 |
| Rafael Godeiro | RN | 760º → 4782º | ↓ 4022 |
| Araras | SP | 1792º → 4863º | ↓ 3071 |
