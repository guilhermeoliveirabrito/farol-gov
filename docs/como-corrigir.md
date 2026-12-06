# Como corrigir cada item

Guia rápido para quem cuida do site ou do e-mail de uma prefeitura. Cada seção corresponde a um item verificado pelo farol-gov. Os exemplos usam Nginx e Apache, que são os mais comuns; se o site fica numa plataforma terceirizada, peça ao fornecedor o equivalente.

Depois de corrigir, você pode conferir na hora com `farol check seu.dominio.gov.br` ou no [TOP do NIC.br](https://top.nic.br/).

## https

**O problema:** o site não responde em HTTPS ou o certificado é inválido (vencido, autoassinado ou emitido para outro nome). Quando o certificado é válido mas vence em menos de 14 dias, o item fica parcial.

**Como resolver:** emita um certificado gratuito com [Let's Encrypt](https://letsencrypt.org/pt-br/getting-started/) usando o `certbot`, que também configura a renovação automática:

```bash
sudo certbot --nginx -d prefeitura.uf.gov.br -d www.prefeitura.uf.gov.br
```

Certificado vencido quase sempre é renovação manual esquecida. Automatize.

## redirect

**O problema:** quem digita o endereço sem `https://` continua navegando sem criptografia.

**Nginx:**

```nginx
server {
    listen 80;
    server_name prefeitura.uf.gov.br www.prefeitura.uf.gov.br;
    return 301 https://$host$request_uri;
}
```

**Apache:**

```apache
<VirtualHost *:80>
    ServerName prefeitura.uf.gov.br
    Redirect permanent / https://prefeitura.uf.gov.br/
</VirtualHost>
```

## tls

**O problema:** o servidor só negocia TLS 1.0 ou 1.1, que estão obsoletos desde a [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996).

**Nginx:** `ssl_protocols TLSv1.2 TLSv1.3;`

**Apache:** `SSLProtocol -all +TLSv1.2 +TLSv1.3`

O [gerador de configuração da Mozilla](https://ssl-config.mozilla.org/) monta o bloco completo para o seu servidor.

## tls_antigo

**O problema:** mesmo negociando TLS 1.2 com navegadores modernos, o servidor ainda aceita TLS 1.0 ou 1.1 se alguém pedir. Um atacante na rede pode forçar essa versão mais fraca.

**Como resolver:** a mesma configuração do item anterior desliga as versões antigas: `ssl_protocols TLSv1.2 TLSv1.3;` no Nginx ou `SSLProtocol -all +TLSv1.2 +TLSv1.3` no Apache. Para conferir:

```bash
openssl s_client -connect prefeitura.uf.gov.br:443 -tls1_1 </dev/null
```

Se aparecer um certificado na resposta, o servidor ainda aceita TLS 1.1.

## hsts

**O problema:** sem HSTS, um atacante na mesma rede (Wi-Fi público, por exemplo) consegue forçar o navegador a usar HTTP.

**Como resolver:** depois que o HTTPS estiver funcionando em tudo, adicione o header. Comece com um valor baixo e aumente para 1 ano quando tiver certeza de que nada quebrou:

```nginx
add_header Strict-Transport-Security "max-age=31536000" always;
```

Cuidado com `includeSubDomains`: só use se **todos** os subdomínios tiverem HTTPS.

## headers

**O problema:** faltam proteções baratas contra ataques comuns no navegador.

```nginx
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;
```

```apache
Header always set X-Content-Type-Options "nosniff"
Header always set X-Frame-Options "SAMEORIGIN"
```

`X-Frame-Options` impede que o site seja carregado dentro de um iframe em outro domínio (clickjacking). Quem já usa Content-Security-Policy pode usar `frame-ancestors 'self'` no lugar.

## conteudo_misto

**O problema:** a página abre em HTTPS, mas puxa scripts, estilos, iframes ou imagens por `http://`. Esse pedaço viaja sem criptografia e pode ser trocado no caminho; no caso de um script, isso permite alterar a página inteira.

**Como resolver:** troque `http://` por `https://` nos endereços dos recursos (ou use endereços relativos, como `/js/site.js`). Para achar os culpados, abra o site no navegador, aperte F12 e veja os avisos de "Mixed Content" no console. Uma rede de segurança é adicionar o header:

```nginx
add_header Content-Security-Policy "upgrade-insecure-requests" always;
```

## cookies

**O problema:** cookies sem `Secure` podem viajar por conexão sem criptografia; sem `HttpOnly`, podem ser lidos por qualquer script na página (inclusive um injetado por ataque). Se for o cookie de sessão, alguém pode sequestrar o login.

**Como resolver:** em PHP, que é o mais comum em sites de prefeitura:

```ini
; php.ini
session.cookie_secure = 1
session.cookie_httponly = 1
session.cookie_samesite = "Lax"
```

Em outras plataformas, procure a opção de "secure cookies" ou adicione `Secure; HttpOnly; SameSite=Lax` ao `Set-Cookie`.

## security_txt

**O problema:** um pesquisador que encontra uma falha no site não sabe para quem avisar.

**Como resolver:** crie o arquivo `/.well-known/security.txt` ([RFC 9116](https://www.rfc-editor.org/rfc/rfc9116)), servido como `text/plain`:

```
Contact: mailto:seguranca@prefeitura.uf.gov.br
Expires: 2027-12-31T23:59:00.000Z
Preferred-Languages: pt, en
```

O campo `Expires` é obrigatório. Lembre de atualizar a data antes de vencer.

## versao_exposta

**O problema:** o servidor anuncia em cada resposta qual software e qual versão usa (`Server: Apache/2.4.29 (Ubuntu)`, `X-Powered-By: PHP/7.4.3`) ou o site traz `<meta name="generator" content="WordPress 6.4.3">`. Quem procura alvos cruza a versão com a lista de falhas conhecidas e já sabe o que testar.

**Como resolver:**

- Apache: `ServerTokens Prod` e `ServerSignature Off`.
- nginx: `server_tokens off;`.
- PHP: `expose_php = Off` no `php.ini`.
- IIS/ASP.NET: `<httpRuntime enableVersionHeader="false" />` e remover o header `X-Powered-By` nas configurações de resposta.
- WordPress: remover o gerador com `remove_action('wp_head', 'wp_generator');` (vários plugins de segurança fazem isso).

Esconder a versão não substitui atualizar o software, mas tira o atalho de quem varre a internet atrás de versões antigas.

## dnssec

**O problema:** sem DNSSEC, respostas de DNS podem ser falsificadas e o cidadão pode ser levado a um servidor falso.

**Como resolver:** são duas etapas. Quem hospeda o DNS do domínio assina a zona, e a zona "de cima" publica um registro DS apontando para a chave.

- **Domínio registrado direto no Registro.br** (ex.: `prefeitura.gov.br`, `cidade.com.br`): se o DNS for o do próprio Registro.br, o DNSSEC já vem ativado. Se for outro provedor (Cloudflare, hospedagem, servidor próprio), ative a assinatura lá e cadastre o DS no painel do Registro.br.
- **Subdomínio do estado** (ex.: `cidade.pe.gov.br`, o caso da maioria das prefeituras): o DS precisa ser publicado na zona do estado (`pe.gov.br`), que é administrada pelo governo estadual. Assine a sua zona e peça ao órgão de TI do estado para publicar o DS. Isso explica parte da baixa adoção: depende de duas equipes diferentes.

Os [tutoriais de DNS e DNSSEC do Registro.br](https://registro.br/tecnologia/dnssec/tutoriais/) explicam a parte técnica. Atenção: DS errado ou assinatura vencida deixam o domínio **fora do ar** para quem usa resolvedor validador, então teste antes com o [DNSViz](https://dnsviz.net/).

## caa

**O problema:** sem registro CAA, qualquer autoridade certificadora do mundo pode emitir um certificado para o domínio. Com CAA, só as que você escolher.

**Como resolver:** publique um registro CAA com a autoridade que você usa (Let's Encrypt, por exemplo) e um e-mail para avisos:

```
prefeitura.uf.gov.br.  CAA  0 issue "letsencrypt.org"
prefeitura.uf.gov.br.  CAA  0 iodef "mailto:seguranca@prefeitura.uf.gov.br"
```

O CAA vale para os subdomínios, então um registro em `uf.gov.br`, publicado pelo governo do estado, já protege todas as prefeituras abaixo dele.

## spf

**O problema:** não há uma lista de servidores autorizados a enviar e-mail em nome do domínio.

**Como resolver:** publique um registro TXT no domínio com todos os serviços que enviam e-mail por vocês (servidor próprio, Google Workspace, Microsoft 365, sistema de nota fiscal etc.) e termine com `-all` ou `~all`:

```
prefeitura.uf.gov.br.  TXT  "v=spf1 include:_spf.google.com include:spf.protection.outlook.com -all"
```

- Só pode existir **um** registro SPF por domínio.
- Nunca use `+all`: ele autoriza qualquer servidor do mundo.
- O SPF tem limite de 10 consultas de DNS (`include`, `a`, `mx`, `redirect`..., contando as que existem dentro de cada `include`). Passou disso, ele quebra: quem recebe ignora o registro e o farol-gov reprova o item. Para enxugar, troque `a` e `mx` por `ip4:`/`ip6:` com os endereços dos servidores e tire `include` de serviço que a prefeitura não usa mais.

## dmarc

**O problema:** sem DMARC com política de bloqueio, qualquer pessoa consegue mandar e-mail "da prefeitura" e ele chega na caixa de entrada. É o golpe mais comum contra servidores e cidadãos.

**Como resolver**, em etapas para não bloquear e-mail legítimo:

1. Comece só monitorando, recebendo relatórios:
   ```
   _dmarc.prefeitura.uf.gov.br.  TXT  "v=DMARC1; p=none; rua=mailto:dmarc@prefeitura.uf.gov.br"
   ```
2. Durante algumas semanas, leia os relatórios e corrija SPF e DKIM dos serviços legítimos que aparecerem falhando.
3. Suba para `p=quarantine` (vai para o spam).
4. Quando estiver tranquilo, `p=reject`.

No farol-gov, `p=none` conta como parcial: é um bom começo, mas ainda não protege ninguém.

## email_tls

**O problema:** sem MTA-STS, um e-mail enviado para a prefeitura pode ser entregue sem criptografia se alguém no caminho atrapalhar a negociação do TLS. Quem está no meio lê ou desvia a mensagem, e nenhum dos lados percebe.

**Como resolver** ([RFC 8461](https://www.rfc-editor.org/rfc/rfc8461)):

1. Publique a política em `https://mta-sts.prefeitura.uf.gov.br/.well-known/mta-sts.txt`:
   ```
   version: STSv1
   mode: testing
   mx: mail.prefeitura.uf.gov.br
   max_age: 86400
   ```
2. Avise no DNS que a política existe (troque o `id` sempre que mudar o arquivo):
   ```
   _mta-sts.prefeitura.uf.gov.br.  TXT  "v=STSv1; id=20261120"
   ```
3. Peça os relatórios de falha (TLS-RPT):
   ```
   _smtp._tls.prefeitura.uf.gov.br.  TXT  "v=TLSRPTv1; rua=mailto:tls@prefeitura.uf.gov.br"
   ```
4. Depois de algumas semanas sem falhas nos relatórios, troque `mode: testing` por `mode: enforce`.

Quem usa Google Workspace ou Microsoft 365 encontra o passo a passo na documentação do provedor.

## privacidade

Não entra na nota base, mas soma pontos de detalhe. São três coisas na página inicial:

1. **Sem rastreador de terceiros.** Google Analytics, Tag Manager, pixel do Facebook, Hotjar, Clarity e afins mandam para fora o que o cidadão faz no site. Se a prefeitura precisa de estatística de acesso, dá para usar uma ferramenta instalada no próprio servidor (Matomo, por exemplo) ou só o log do servidor.
2. **Link para a política de privacidade.** Um link no rodapé com "Política de privacidade" ou "LGPD", levando para a página que explica que dados o site coleta e para quê (LGPD, art. 9º).
3. **Encarregado de dados.** A LGPD (art. 41, §1º) manda divulgar a identidade e o contato do encarregado, de preferência no site. Basta o nome e um e-mail no rodapé ou na página de privacidade, com a palavra "Encarregado" ou "DPO" visível na página inicial.
