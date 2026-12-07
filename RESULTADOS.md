# Resultados

Varredura de 2026-12-07. 5392 domínios verificados, 4924 acessíveis (468 não responderam e ficaram fora da nota).

40 municípios acessíveis ficaram fora do ranking porque o domínio cadastrado precisa de revisão (fora do `.gov.br` ou repetido em mais de um município). Lista em [data/revisar_wikidata.csv](data/revisar_wikidata.csv).

Metodologia: [docs/metodologia.md](docs/metodologia.md). Dados completos: [data/resultados/latest.json](data/resultados/latest.json).

## Conceitos

| Conceito | Municípios | % |
|---|---|---|
| A | 29 | 0.6% |
| B | 366 | 7.5% |
| C | 3120 | 63.9% |
| D | 1275 | 26.1% |
| F | 94 | 1.9% |

## Adoção de cada item

| Item | Atende | Parcial |
|---|---|---|
| HTTPS com certificado válido | 95.3% | 1.5% |
| HTTP redireciona para HTTPS | 66.1% | 0.0% |
| TLS 1.2 ou superior | 99.4% | 0.0% |
| Recusa TLS 1.0 e 1.1 | 68.0% | 0.0% |
| HSTS (1 ano ou mais) | 26.5% | 2.1% |
| Headers de segurança | 31.0% | 19.8% |
| Sem conteúdo misto | 91.9% | 3.5% |
| Cookies com Secure e HttpOnly | 66.4% | 4.8% |
| security.txt | 0.5% | 0.0% |
| Não mostra a versão do software | 65.7% | 0.0% |
| DNSSEC | 1.9% | 0.0% |
| CAA (quem pode emitir certificado) | 26.0% | 0.0% |
| SPF | 86.8% | 7.9% |
| DMARC bloqueando e-mail falso | 28.8% | 37.8% |
| E-mail com TLS obrigatório (MTA-STS) | 0.3% | 0.3% |
| Privacidade (LGPD) na página inicial | 29.2% | 58.2% |

## Ranking por estado

| # | UF | Nota média | Municípios avaliados |
|---|---|---|---|
| 1 | SE | 79.3 | 73 |
| 2 | AC | 69.9 | 21 |
| 3 | CE | 67.6 | 180 |
| 4 | RR | 66.1 | 14 |
| 5 | GO | 65.5 | 233 |
| 6 | PR | 64.1 | 298 |
| 7 | RO | 62.8 | 42 |
| 8 | AP | 62.5 | 14 |
| 9 | BA | 61.6 | 411 |
| 10 | AM | 61.1 | 55 |
| 11 | RN | 60.5 | 165 |
| 12 | RJ | 59.9 | 89 |
| 13 | ES | 59.7 | 70 |
| 14 | MA | 59.4 | 200 |
| 15 | PE | 59.1 | 181 |
| 16 | AL | 58.0 | 100 |
| 17 | TO | 57.8 | 122 |
| 18 | SP | 57.8 | 631 |
| 19 | MS | 56.9 | 76 |
| 20 | MT | 56.9 | 141 |
| 21 | RS | 56.9 | 428 |
| 22 | SC | 56.0 | 97 |
| 23 | MG | 56.0 | 843 |
| 24 | PI | 55.2 | 183 |
| 25 | PB | 52.7 | 217 |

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
| https | 418 | timeout |
| redirect | 384 | timeout |
| tls | 418 | timeout |
| tls_antigo | 418 | timeout |
| hsts | 14 | dominio nao resolve |
| headers | 501 | timeout |
| conteudo_misto | 544 | timeout |
| cookies | 501 | timeout |
| security_txt | 30 | dominio nao resolve |
| versao_exposta | 501 | timeout |
| dnssec | 61 | LifetimeTimeout |
| caa | 47 | LifetimeTimeout |
| spf | 85 | LifetimeTimeout |
| dmarc | 85 | LifetimeTimeout |
| email_tls | 85 | LifetimeTimeout |
| privacidade | 552 | timeout |

Comparação com a varredura de 2026-12-02: 4613 cidades mudaram de posição.

## Quem mais subiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Barracão | RS | 3908º → 1016º | ↑ 2892 |
| Centralina | MG | 3860º → 1313º | ↑ 2547 |
| Bom Progresso | RS | 4168º → 1730º | ↑ 2438 |
| Santa Tereza do Oeste | PR | 3212º → 878º | ↑ 2334 |
| Sigefredo Pacheco | PI | 3795º → 1642º | ↑ 2153 |
| Rio Pomba | MG | 2453º → 324º | ↑ 2129 |
| Cajuri | MG | 2453º → 328º | ↑ 2125 |
| Bela Vista de Minas | MG | 2453º → 348º | ↑ 2105 |
| Muniz Freire | ES | 2453º → 348º | ↑ 2105 |
| Vermelho Novo | MG | 3913º → 2004º | ↑ 1909 |

## Quem mais caiu

| Município | UF | Posição | Variação |
|---|---|---|---|
| Porto Grande | AP | 1321º → 4725º | ↓ 3404 |
| Porto Seguro | BA | 2037º → 4736º | ↓ 2699 |
| Borda da Mata | MG | 2424º → 4777º | ↓ 2353 |
| Ribas do Rio Pardo | MS | 2738º → 4772º | ↓ 2034 |
| Capitão Leônidas Marques | PR | 1410º → 3420º | ↓ 2010 |
| Pimenteiras | PI | 2693º → 4690º | ↓ 1997 |
| Campina Grande | PB | 1373º → 2825º | ↓ 1452 |
| Pedras de Maria da Cruz | MG | 2885º → 4088º | ↓ 1203 |
| Nova Petrópolis | RS | 2405º → 3596º | ↓ 1191 |
| Rorainópolis | RR | 1179º → 2248º | ↓ 1069 |
