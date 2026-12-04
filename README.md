# 🤖 Robô de Trading Bybit — RSI + EMA Cross

Robô automatizado para a Bybit que opera futuros perpétuos usando a estratégia
**EMA Crossover (9/21) filtrada pelo RSI (14)**.

---

## 📁 Arquivos

| Arquivo | Descrição |
|---|---|
| `bot.py` | Robô principal — loop de trading |
| `config.py` | **Edite aqui** — chaves, par, risco |
| `backtest.py` | Testa a estratégia em dados históricos |
| `requirements.txt` | Dependências Python |
| `bot.log` | Log gerado automaticamente ao rodar |
| `teste_ordem.py` | Testa o envio de ordens na API |
| `teste_spot.py` | Testa conexão e dados do mercado spot |

---

## ⚙️ Instalação

```bash
# 1. Crie um ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 2. Instale as dependências
pip install -r requirements.txt
```

---

## 🔑 Configuração

1. Acesse https://www.bybit.com/app/user/api-management
2. Crie uma API Key com permissão de **Leitura + Ordens**
3. Abra `config.py` e preencha:

```python
API_KEY    = "sua_key_aqui"
API_SECRET = "seu_secret_aqui"
SYMBOL     = "BTCUSDT"    # par a operar
QUANTITY   = 0.001        # tamanho da ordem
TESTNET    = True         # mude para False quando quiser conta real
```

---

## 🧪 Testando com Backtest

Antes de rodar com dinheiro real, teste a estratégia:

```bash
python backtest.py
```

O resultado aparece no terminal e é salvo em `backtest_resultado.csv`.

---

## 🚀 Rodando o Robô

```bash
# Modo testnet (simulado) — sem risco
python bot.py

# Quando quiser conta real, mude TESTNET = False no config.py
```

O robô verifica o mercado a cada `SLEEP_SECONDS` segundos (padrão: 60s).

---

## 📊 Estratégia

```
EMA 9 cruza ACIMA da EMA 21  +  RSI < 70  →  COMPRA (Long)
EMA 9 cruza ABAIXO da EMA 21 +  RSI > 30  →  VENDA  (Short)

Stop Loss  : 1.5%  (configurável)
Take Profit: 3.0%  (relação risco/retorno 1:2)
```

---

## ⚠️ Avisos Importantes

- **Sempre teste no TESTNET antes de usar dinheiro real**
- Trading automatizado envolve risco de perda de capital
- Use apenas capital que você pode perder
- O robô não garante lucro — nenhum sistema garante

---

## 🛠️ Personalizações comuns

| O que mudar | Onde |
|---|---|
| Par (BTC → ETH) | `SYMBOL` em config.py |
| Timeframe (15m → 1h) | `TIMEFRAME = "60"` |
| Tamanho da ordem | `QUANTITY` |
| Stop Loss / Take Profit | `STOP_LOSS_PCT` / `TAKE_PROFIT_PCT` |
| Períodos do EMA | `EMA_FAST` / `EMA_SLOW` |

