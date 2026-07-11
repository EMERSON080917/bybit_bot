# Blog TechClaro — Como publicar e ser aprovado no Google AdSense

Este diretório (`docs/`) contém um blog de tecnologia estático, pronto para
hospedagem gratuita e estruturado seguindo os requisitos do Google AdSense.

## O que já está incluído

- ✅ **6 artigos originais** e aprofundados (IA, senhas, Python, nuvem, notebook, blockchain)
- ✅ **Política de Privacidade** completa (cookies, AdSense/DoubleClick, LGPD) — obrigatória para o AdSense
- ✅ **Termos de Uso**
- ✅ **Páginas Sobre e Contato** — o AdSense valoriza sites com identidade clara
- ✅ **Navegação clara** e layout responsivo (celular, tablet e desktop), com modo escuro automático
- ✅ **SEO básico**: títulos, meta descriptions, HTML semântico, `sitemap.xml` e `robots.txt`
- ✅ **Espaços reservados para anúncios** já posicionados nos artigos

## Passo 1 — Publicar o site

### Opção A: GitHub Pages (grátis)
1. Faça o merge desta branch na `master`.
2. No GitHub, vá em **Settings → Pages**.
3. Em "Source", escolha **Deploy from a branch**, branch `master`, pasta **/docs**.
4. O site ficará no ar em `https://SEU-USUARIO.github.io/bybit_bot/`.

> ⚠️ **Importante para o AdSense:** o Google **não aceita** endereços
> `github.io` no AdSense — é preciso ter um **domínio próprio**
> (ex.: `www.seusite.com.br`). Registre um domínio (Registro.br, a partir de
> ~R$ 40/ano) e configure-o como domínio personalizado no GitHub Pages
> (Settings → Pages → Custom domain), ou use as opções B/C.

### Opção B: Netlify / Vercel / Cloudflare Pages (grátis)
Conecte o repositório e aponte a pasta de publicação para `docs/`.
Depois vincule seu domínio próprio no painel do serviço.

### Opção C: Hospedagem tradicional
Envie o conteúdo da pasta `docs/` para a raiz do seu servidor via FTP.

## Passo 2 — Ajustar o domínio nos arquivos

Substitua `https://www.seusite.com.br` pelo seu domínio real em:
- `sitemap.xml` (todas as URLs)
- `robots.txt` (linha do Sitemap)
- Tags `<link rel="canonical">` no `<head>` de cada página HTML

Busca e troca rápida (Linux/Mac, dentro da pasta `docs/`):
```bash
grep -rl "www.seusite.com.br" . | xargs sed -i 's|www.seusite.com.br|www.SEUDOMINIO.com.br|g'
```

## Passo 3 — Antes de solicitar o AdSense

1. **Cadastre o site no Google Search Console** (search.google.com/search-console) e envie o `sitemap.xml`.
2. **Aguarde a indexação** e, idealmente, algum tráfego orgânico. Sites com 2–3 meses de vida e conteúdo em crescimento têm taxa de aprovação muito maior.
3. **Publique novos artigos com frequência** (1–2 por semana). Quanto mais conteúdo original, melhor. O mínimo confortável para aprovação costuma ser 15–20 artigos.
4. **Personalize a página Sobre e o Contato** com suas informações reais.
5. Confira que **todas as páginas carregam sem erro** e sem links quebrados.

## Passo 4 — Solicitar o AdSense

1. Acesse [adsense.google.com](https://adsense.google.com) e cadastre o seu domínio.
2. O Google fornecerá um código `<script>` de verificação. Cole-o dentro do
   `<head>` de **todas as páginas** — cada arquivo HTML já tem um comentário
   marcando o local exato:
   ```html
   <!-- GOOGLE ADSENSE: cole aqui o script do AdSense após a aprovação -->
   ```
3. Crie o arquivo `ads.txt` na raiz do site com a linha fornecida pelo AdSense
   (ex.: `google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0`).
4. Aguarde a análise (de alguns dias a 4 semanas).

## Passo 5 — Depois da aprovação

- Ative os **anúncios automáticos** no painel do AdSense, ou
- Crie blocos de anúncio manuais e cole o código deles no lugar das `<div class="espaco-anuncio">` dos artigos.

## Motivos comuns de reprovação (e como este blog já evita)

| Motivo de reprovação            | Situação neste blog                          |
|---------------------------------|----------------------------------------------|
| Conteúdo insuficiente           | 6 artigos longos — continue publicando       |
| Conteúdo copiado                | Todos os textos são originais                |
| Sem política de privacidade     | Incluída, com cláusulas de cookies e AdSense |
| Navegação confusa               | Menu fixo + rodapé com todas as páginas      |
| Site fora do ar / em construção | Publique antes de solicitar                  |
| Domínio não próprio             | Use domínio registrado (Passo 1)             |

## Estrutura de arquivos

```
docs/
├── index.html                  # Página inicial com a lista de artigos
├── sobre.html                  # Quem somos
├── contato.html                # Contato
├── politica-de-privacidade.html
├── termos-de-uso.html
├── sitemap.xml
├── robots.txt
├── css/style.css               # Estilo (responsivo + modo escuro)
└── artigos/                    # Um arquivo HTML por artigo
```

Para **adicionar um novo artigo**: copie um arquivo de `artigos/`, edite o
conteúdo, adicione o card correspondente no `index.html` e uma entrada no
`sitemap.xml`.
