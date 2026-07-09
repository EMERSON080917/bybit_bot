# Simulador CLT × PJ

Aplicativo web mobile-first para comparar um salário CLT com um faturamento PJ
(Simples Nacional) e ver quanto sobra de verdade em cada regime.

## Como usar no celular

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
