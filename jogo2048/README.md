# 🎮 Jogo 2048 — App Android

Jogo de quebra-cabeça 2048 feito em HTML5/JavaScript e empacotado como app
Android com [Capacitor](https://capacitorjs.com/), pronto para ser publicado
na Google Play Store.

---

## 📁 Estrutura

| Arquivo | Descrição |
|---|---|
| `www/index.html` | O jogo completo (HTML + CSS + JS em um arquivo só) |
| `capacitor.config.json` | Identidade do app (`com.emerson.jogo2048`) |
| `package.json` | Dependências do Capacitor |
| `../.github/workflows/build-android.yml` | Build automático do APK no GitHub |

---

## ▶️ Testar agora (sem instalar nada)

Abra o arquivo `www/index.html` em qualquer navegador — funciona no celular
com gestos de deslizar e no computador com as setas do teclado.

---

## 📦 Gerar o APK pelo GitHub (sem computador)

1. Vá na aba **Actions** do repositório no GitHub
2. Escolha o workflow **"Build APK do Jogo 2048"** → **Run workflow**
3. Quando terminar, baixe o arquivo `jogo2048-apk` na seção **Artifacts**
4. Instale o APK no seu Android para testar (permita "fontes desconhecidas")

> Esse APK é a versão **debug**, para testes. Para a Play Store é preciso a
> versão **release assinada** (veja abaixo).

---

## 🏪 Publicar na Play Store — passo a passo

### 1. Criar conta de desenvolvedor
- Acesse https://play.google.com/console/signup
- Taxa única de **US$ 25** (paga uma vez, vale para sempre)

### 2. Gerar a chave de assinatura (keystore)
Em um computador com Java instalado:

```bash
keytool -genkey -v -keystore jogo2048.keystore \
  -alias jogo2048 -keyalg RSA -keysize 2048 -validity 10000
```

⚠️ **Guarde esse arquivo e a senha com muito cuidado** — sem eles você não
consegue atualizar o app depois.

### 3. Gerar o AAB assinado (formato exigido pela Play Store)

```bash
cd jogo2048
npm install
npx cap add android
npx cap sync android
cd android
./gradlew bundleRelease
```

O arquivo sai em `android/app/build/outputs/bundle/release/app-release.aab`
(assine com a keystore via Android Studio ou configure a assinatura no
`android/app/build.gradle`).

### 4. Enviar na Play Console
1. **Criar app** → nome "Jogo 2048" (ou o nome que quiser), idioma português
2. Preencher a ficha: descrição, ícone (512×512), capturas de tela
3. Preencher os formulários de classificação de conteúdo e privacidade
4. Em **Produção** → **Criar nova versão** → enviar o `.aab`
5. Enviar para revisão do Google (leva de algumas horas a alguns dias)

---

## 🛠️ Personalizar

| O que mudar | Onde |
|---|---|
| Nome do app | `appName` em `capacitor.config.json` |
| ID do pacote | `appId` em `capacitor.config.json` (defina ANTES de publicar; não pode mudar depois) |
| Cores e visual | Seção `<style>` de `www/index.html` |
| Tamanho do tabuleiro | Constante `SIZE` em `www/index.html` |
