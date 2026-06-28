"""
=============================================================
  BACKTEST  —  Testa a estratégia RSI + EMA em dados reais
=============================================================
  Uso:  python backtest.py
  Não precisa de API Key — usa dados públicos da Bybit.
=============================================================
"""

from pybit.unified_trading import HTTP
import pandas as pd
import numpy as np
from config import (
    SYMBOL, TIMEFRAME, EMA_FAST, EMA_SLOW, RSI_PERIOD,
    RSI_OVERSOLD, RSI_OVERBOUGHT, STOP_LOSS_PCT, TAKE_PROFIT_PCT
)

session = HTTP(testnet=False)   # dados públicos, sem autenticação


def get_klines(limit=1000):
    resp = session.get_kline(
        category="linear", symbol=SYMBOL, interval=TIMEFRAME, limit=limit
    )
    data = resp["result"]["list"]
    df = pd.DataFrame(data, columns=[
        "timestamp", "open", "high", "low", "close", "volume", "turnover"
    ])
    df = df.astype({"open": float, "high": float, "low": float,
                    "close": float, "volume": float})
    df["timestamp"] = pd.to_datetime(df["timestamp"].astype(int), unit="ms")
    df.sort_values("timestamp", inplace=True)
    df.reset_index(drop=True, inplace=True)
    return df


def calc_ema(s, p): return s.ewm(span=p, adjust=False).mean()


def calc_rsi(s, p=14):
    d = s.diff()
    g = d.clip(lower=0).rolling(p).mean()
    l = (-d.clip(upper=0)).rolling(p).mean()
    return 100 - (100 / (1 + g / l.replace(0, np.nan)))


def run_backtest():
    print(f"\n{'='*55}")
    print(f"  BACKTEST  |  {SYMBOL}  |  {TIMEFRAME}m")
    print(f"{'='*55}")

    df = get_klines(500)
    df["ema_fast"] = calc_ema(df["close"], EMA_FAST)
    df["ema_slow"] = calc_ema(df["close"], EMA_SLOW)
    df["rsi"]      = calc_rsi(df["close"], RSI_PERIOD)

    trades = []
    position = None

    for i in range(1, len(df)):
        row  = df.iloc[i]
        prev = df.iloc[i - 1]
        price = row["close"]

        cross_up   = prev["ema_fast"] <= prev["ema_slow"] and row["ema_fast"] > row["ema_slow"]
        cross_down = prev["ema_fast"] >= prev["ema_slow"] and row["ema_fast"] < row["ema_slow"]

        if cross_up and row["rsi"] < RSI_OVERBOUGHT and position is None:
            position = {"side": "Buy", "entry": price, "time": row["timestamp"]}

        elif cross_down and row["rsi"] > RSI_OVERSOLD and position is None:
            position = {"side": "Sell", "entry": price, "time": row["timestamp"]}

        elif position:
            entry = position["entry"]
            if position["side"] == "Buy":
                pnl_pct = (price - entry) / entry
                hit_sl  = price <= entry * (1 - STOP_LOSS_PCT)
                hit_tp  = price >= entry * (1 + TAKE_PROFIT_PCT)
                close_signal = cross_down
            else:
                pnl_pct = (entry - price) / entry
                hit_sl  = price >= entry * (1 + STOP_LOSS_PCT)
                hit_tp  = price <= entry * (1 - TAKE_PROFIT_PCT)
                close_signal = cross_up

            if hit_sl or hit_tp or close_signal:
                final_pct = -STOP_LOSS_PCT if hit_sl else (TAKE_PROFIT_PCT if hit_tp else pnl_pct)
                reason    = "SL" if hit_sl else ("TP" if hit_tp else "Sinal")
                trades.append({
                    "lado"   : position["side"],
                    "entrada": entry,
                    "saída"  : price,
                    "PnL%"   : round(final_pct * 100, 2),
                    "motivo" : reason,
                    "abertura": position["time"],
                    "fechamento": row["timestamp"],
                })
                position = None

    # ── Resultados ────────────────────────────────────────
    if not trades:
        print("  Nenhum trade executado no período.")
        return

    df_t = pd.DataFrame(trades)
    wins  = df_t[df_t["PnL%"] > 0]
    loses = df_t[df_t["PnL%"] <= 0]

    total_pnl  = df_t["PnL%"].sum()
    win_rate   = len(wins) / len(df_t) * 100
    avg_win    = wins["PnL%"].mean() if len(wins) else 0
    avg_loss   = loses["PnL%"].mean() if len(loses) else 0

    print(f"\n  Trades totais : {len(df_t)}")
    print(f"  Vencedores    : {len(wins)}  ({win_rate:.1f}%)")
    print(f"  Perdedores    : {len(loses)}")
    print(f"  PnL total     : {total_pnl:+.2f}%")
    print(f"  Média ganho   : {avg_win:+.2f}%")
    print(f"  Média perda   : {avg_loss:+.2f}%")
    print(f"\n  Últimos 10 trades:")
    print(df_t[["lado","entrada","saída","PnL%","motivo"]].tail(10).to_string(index=False))
    print(f"\n{'='*55}\n")

    # Salva CSV
    df_t.to_csv("backtest_resultado.csv", index=False)
    print("  ✅ Resultado salvo em backtest_resultado.csv\n")


if __name__ == "__main__":
    run_backtest()
