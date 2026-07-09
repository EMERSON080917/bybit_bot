# Guia: publicar o CLT × PJ na Play Store

Checklist completo, na ordem. O que já está pronto neste repositório está marcado.

## O que já está pronto ✅

- [x] Projeto Android no formato exigido (`android-play/`, AAB, targetSdk 35, ícone adaptativo)
- [x] Build automático em nuvem (GitHub Actions → aba **Actions** → "Build Android (Play Store)")
- [x] Política de privacidade (`privacidade.html`)
- [x] Materiais da loja em `play-assets/`: ícone 512×512, banner 1024×500 e capturas de tela

## Passo 1 — Conta de desenvolvedor (você)

1. Acesse [play.google.com/console/signup](https://play.google.com/console/signup).
2. Pague a taxa única de **US$ 25** e complete a verificação de identidade (documento com foto).
3. Aguarde a aprovação (normalmente 1–2 dias).

## Passo 2 — Gerar o pacote (AAB)

1. No GitHub, abra a aba **Actions** → workflow **Build Android (Play Store)** → **Run workflow**.
2. Ao terminar, baixe o artefato `clt-vs-pj-play`. Dentro dele:
   - `CLTxPJ-play.aab` → é o arquivo que a Play Store recebe
   - `CLTxPJ-release.apk` → para testar no seu celular antes de enviar

### Chave de assinatura definitiva (faça uma vez)

Sem configuração, o build usa uma chave provisória. Antes do envio definitivo:

1. No seu computador (ou no [Google Cloud Shell](https://shell.cloud.google.com), que é grátis e já tem as ferramentas):
   ```
   keytool -genkeypair -keystore minha-chave.keystore -alias cltpj \
     -keyalg RSA -keysize 2048 -validity 10950
   base64 -w0 minha-chave.keystore
   ```
2. No GitHub: **Settings → Secrets and variables → Actions → New repository secret**
   - `PLAY_KEYSTORE_B64` = o texto gigante gerado pelo `base64`
   - `PLAY_KEYSTORE_PASS` = a senha que você escolheu
3. Rode o workflow de novo. **Guarde o arquivo `.keystore` e a senha para sempre** —
   é a sua identidade de desenvolvedor. Na Play Console, aceite o
   **Play App Signing** (padrão): o Google guarda a chave final e a sua vira só a chave de envio.

## Passo 3 — Criar o app na Play Console

1. **Criar app** → nome "CLT × PJ — Simulador", idioma português (Brasil), tipo App, gratuito.
2. Em **Produção → Criar versão**, envie o `CLTxPJ-play.aab`.
3. Preencha a ficha da loja com os arquivos de `play-assets/`:
   - Ícone: `icon-512.png` · Banner: `feature-1024x500.png` · Capturas: `screenshot-*.png`
   - Descrição curta: "Compare CLT e PJ e veja quanto sobra de verdade em cada regime."
4. **Política de privacidade**: publique o `privacidade.html` em uma URL pública.
   O jeito mais fácil: GitHub → Settings → Pages → Deploy from branch → `master` →
   a URL fica `https://emerson080917.github.io/bybit_bot/clt_vs_pj/privacidade.html`.
5. **Segurança dos dados**: declare que o app **não coleta nem compartilha dados** (é verdade — funciona offline e sem permissões).
6. **Classificação de conteúdo**: questionário → app utilitário, sem conteúdo sensível → classificação livre.

## Passo 4 — Teste fechado obrigatório

Contas pessoais novas precisam, antes de publicar ao público:

1. Criar uma faixa de **Teste fechado** e convidar **12 testadores** (e-mails ou grupo Google).
2. Manter os 12 testadores com o app instalado por **14 dias seguidos**.
3. Depois disso, solicitar acesso à **Produção** no botão que aparece na Console.

Dica: amigos, família e colegas contam. Mande o link de convite do teste no WhatsApp.

## Passo 5 — Monetização (depois de publicado)

- **AdMob** (anúncios): crie conta em [admob.google.com](https://admob.google.com), me peça a
  integração que eu adiciono o banner + intersticial no app com os seus IDs de bloco.
- **Versão Pro** (compra única, remove anúncios + exporta PDF): configurar produto no
  Play Billing na Console; a integração no app também posso preparar.
- **Afiliados de contabilidade**: um botão "Abrir minha empresa" apontando para seu
  link de afiliado (Contabilizei e similares têm programa próprio).

## Custos e prazos resumidos

| Item | Valor / prazo |
|---|---|
| Conta de desenvolvedor | US$ 25 (uma vez) |
| Teste fechado | 12 testadores × 14 dias |
| Revisão do Google | 1–7 dias por envio |
| Manutenção | atualizar targetSdk ~1×/ano |
