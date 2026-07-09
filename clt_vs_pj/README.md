# Simulador CLT × PJ

Aplicativo para comparar um salário CLT com um faturamento PJ
(Simples Nacional) e ver quanto sobra de verdade em cada regime.

## Instalar no Android (APK)

1. Baixe o arquivo [`CLTxPJ.apk`](CLTxPJ.apk) no celular
   (no GitHub: toque no arquivo → botão de download).
2. Abra o arquivo baixado e confirme a instalação. Se o Android pedir,
   autorize a **instalação de apps de fontes desconhecidas** para o navegador.
3. O app "CLT x PJ" aparece na lista de aplicativos e funciona 100% offline.

O APK é um WebView mínimo (~11 KB) que embute o `index.html` — sem internet,
sem permissões, sem anúncios. Ele é assinado com uma chave de depuração
(instalação manual); para publicar na Play Store seria preciso assinar com
uma chave própria. Para recompilar: `clt_vs_pj/android/build.sh`
(não precisa do Android SDK — usa javac + dx + pyaxml).

## Usar no navegador (qualquer celular, inclusive iPhone)

1. Abra o arquivo `index.html` em qualquer navegador (ou hospede em qualquer
   serviço de páginas estáticas, como GitHub Pages).
2. No navegador do celular, use **Compartilhar → Adicionar à Tela de Início**
   para instalar como aplicativo.

Não precisa de servidor, internet nem dependências — é um único arquivo HTML.

## O que ele calcula

**Lado CLT**
- INSS progressivo e IRRF (tabelas 2025), com dependentes e desconto simplificado
- Isenção do IR 2026 (renda até R$ 5.000, redução parcial até R$ 7.350) — aproximada
- 13º salário, ⅓ de férias, FGTS (8%) e benefícios (VR/VA/saúde)

**Lado PJ**
- Simples Nacional com alíquota efetiva pelos Anexos III ou V,
  escolhidos automaticamente pelo Fator R (pró-labore ÷ faturamento ≥ 28%)
- INSS (11%) e IRRF sobre o pró-labore
- Contador, outros custos e meses faturados no ano (férias sem faturar)

**Resultado**
- Média mensal do pacote de cada regime, lado a lado
- Quanto o PJ precisa faturar para empatar com o pacote CLT (ponto de equilíbrio)

> Simulação simplificada para comparação — não substitui a orientação de um contador.
