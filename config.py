# =============================================================
#  CONFIGURAÇÕES DO ROBÔ  —  edite aqui antes de rodar
# =============================================================

# ── Credenciais Bybit ─────────────────────────────────────
# Crie suas chaves em: https://www.bybit.com/app/user/api-management
API_KEY    = "iw9h0OxN3SaIzDh7Ba"
API_SECRET = "8UIqRv6yxcT9WuatkouX8q8QsiNuyHvBj6UC"

# ── Par e Timeframe ───────────────────────────────────────
SYMBOL    = "BTCUSDT"   # Par a operar (ex: ETHUSDT, SOLUSDT)
TIMEFRAME = "15"        # Minutos: 1, 3, 5, 15, 30, 60, 240, "D"

# ── Tamanho da ordem ─────────────────────────────────────
# Quantidade do ativo base (ex: 0.001 BTC)
QUANTITY  = 0.001

# ── Parâmetros dos indicadores ────────────────────────────
EMA_FAST   = 9    # EMA rápida
EMA_SLOW   = 21   # EMA lenta
RSI_PERIOD = 14   # Período do RSI

RSI_OVERSOLD   = 20   # RSI abaixo → sobrevendido  (filtra SELL)
RSI_OVERBOUGHT = 80   # RSI acima  → sobrecomprado (filtra BUY)

# ── Gestão de risco ───────────────────────────────────────
STOP_LOSS_PCT   = 0.015   # 1.5% de Stop Loss
TAKE_PROFIT_PCT = 0.030   # 3.0% de Take Profit  (risco/retorno 1:2)

# ── Modo de operação ──────────────────────────────────────
TESTNET = True   # True = testnet (simulado) | False = conta real 🔴

# ── Intervalo de verificação ──────────────────────────────
SLEEP_SECONDS = 60   # Quantos segundos esperar entre cada verificação
