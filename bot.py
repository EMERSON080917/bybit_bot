"""
=============================================================
  ROBO DE TRADING - BYBIT  |  Estrategia: RSI + EMA Cross
=============================================================
"""

import time
import logging
from datetime import datetime
from pybit.unified_trading import HTTP
import pandas as pd
import numpy as np
from config import (
    API_KEY, API_SECRET, SYMBOL, TIMEFRAME, QUANTITY,
    EMA_FAST, EMA_SLOW, RSI_PERIOD,
    RSI_OVERSOLD, RSI_OVERBOUGHT,
    STOP_LOSS_PCT, TAKE_PROFIT_PCT,
    TESTNET, SLEEP_SECONDS
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("bot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger(__name__)

session = HTTP(
    testnet=TESTNET,
    api_key=API_KEY,
    api_secret=API_SECRET,
)


def get_klines(symbol, interval, limit=100):
    resp = session.get_kline(
        category="linear",
        symbol=symbol,
        interval=interval,
        limit=limit,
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


def get_position(symbol):
    resp = session.get_positions(category="linear", symbol=symbol)
    positions = resp["result"]["list"]
    for p in positions:
        if float(p["size"]) > 0:
            return p
    return None


def get_balance():
    try:
        resp = session.get_wallet_balance(accountType="UNIFIED", coin="USDT")
        wallet = resp["result"]["list"][0]["coin"]
        for coin in wallet:
            if coin["coin"] == "USDT":
                val = coin.get("availableToWithdraw") or coin.get("walletBalance") or "0"
                return float(val) if val else 0.0
    except Exception:
        return 0.0
    return 0.0


def calc_ema(series, period):
    return series.ewm(span=period, adjust=False).mean()


def calc_rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0).rolling(period).mean()
    loss = (-delta.clip(upper=0)).rolling(period).mean()
    rs = gain / loss.replace(0, np.nan)
    return 100 - (100 / (1 + rs))


def get_signal(df):
    df["ema_fast"] = calc_ema(df["close"], EMA_FAST)
    df["ema_slow"] = calc_ema(df["close"], EMA_SLOW)
    df["rsi"]      = calc_rsi(df["close"], RSI_PERIOD)

    last = df.iloc[-1]
    prev = df.iloc[-2]

    ema_cross_up   = prev["ema_fast"] <= prev["ema_slow"] and last["ema_fast"] > last["ema_slow"]
    ema_cross_down = prev["ema_fast"] >= prev["ema_slow"] and last["ema_fast"] < last["ema_slow"]

    rsi_ok_buy  = last["rsi"] < RSI_OVERBOUGHT
    rsi_ok_sell = last["rsi"] > RSI_OVERSOLD

    log.info(f"  EMA{EMA_FAST}={last['ema_fast']:.4f}  EMA{EMA_SLOW}={last['ema_slow']:.4f}  RSI={last['rsi']:.1f}")

    if ema_cross_up and rsi_ok_buy:
        return "BUY"
    if ema_cross_down and rsi_ok_sell:
        return "SELL"
    return "HOLD"


def round_price(price, tick=0.1):
    return str(round(round(price / tick) * tick, 8))


def place_order(side, qty, price):
    sl_price = (price * (1 - STOP_LOSS_PCT))   if side == "Buy" else (price * (1 + STOP_LOSS_PCT))
    tp_price = (price * (1 + TAKE_PROFIT_PCT)) if side == "Buy" else (price * (1 - TAKE_PROFIT_PCT))

    params = dict(
        category="linear",
        symbol=SYMBOL,
        side=side,
        orderType="Market",
        qty=str(qty),
        stopLoss=round_price(sl_price),
        takeProfit=round_price(tp_price),
        timeInForce="GoodTillCancel",
        reduceOnly=False,
        closeOnTrigger=False,
    )

    log.info(f"  -> Enviando ordem {side} | qty={qty} | SL={sl_price:.4f} | TP={tp_price:.4f}")
    resp = session.place_order(**params)
    log.info(f"  -> Resposta: {resp['result']}")
    return resp


def close_position(position):
    side = "Sell" if position["side"] == "Buy" else "Buy"
    qty  = float(position["size"])
    log.info(f"  -> Fechando posicao {position['side']} de {qty} {SYMBOL}")
    session.place_order(
        category="linear",
        symbol=SYMBOL,
        side=side,
        orderType="Market",
        qty=str(qty),
        reduceOnly=True,
        timeInForce="GoodTillCancel",
    )


def run():
    log.info("=" * 55)
    log.info("  ROBO BYBIT INICIADO")
    log.info(f"  Par: {SYMBOL} | Timeframe: {TIMEFRAME}m")
    log.info(f"  EMA {EMA_FAST}/{EMA_SLOW} | RSI {RSI_PERIOD}")
    log.info(f"  SL: {STOP_LOSS_PCT*100:.1f}%  TP: {TAKE_PROFIT_PCT*100:.1f}%")
    log.info(f"  Modo: {'TESTNET' if TESTNET else 'REAL'}")
    log.info("=" * 55)

    while True:
        try:
            now = datetime.now().strftime("%H:%M:%S")
            log.info(f"[{now}] Verificando {SYMBOL}...")

            df      = get_klines(SYMBOL, TIMEFRAME)
            signal  = get_signal(df)
            price   = df["close"].iloc[-1]
            pos     = get_position(SYMBOL)
            balance = get_balance()

            log.info(f"  Preco atual: {price:.4f} | Saldo: {balance:.2f} USDT | Sinal: {signal}")

            if signal == "BUY":
                if pos is None:
                    log.info("  COMPRA detectada - abrindo posicao LONG")
                    place_order("Buy", QUANTITY, price)
                elif pos["side"] == "Sell":
                    log.info("  Sinal de COMPRA com SHORT aberto - fechando e invertendo")
                    close_position(pos)
                    time.sleep(1)
                    place_order("Buy", QUANTITY, price)
                else:
                    log.info("  Ja estou LONG - aguardando")

            elif signal == "SELL":
                if pos is None:
                    log.info("  VENDA detectada - abrindo posicao SHORT")
                    place_order("Sell", QUANTITY, price)
                elif pos["side"] == "Buy":
                    log.info("  Sinal de VENDA com LONG aberto - fechando e invertendo")
                    close_position(pos)
                    time.sleep(1)
                    place_order("Sell", QUANTITY, price)
                else:
                    log.info("  Ja estou SHORT - aguardando")

            else:
                log.info("  HOLD - nenhuma acao")

        except KeyboardInterrupt:
            log.info("Robo encerrado pelo usuario.")
            break
        except Exception as e:
            log.error(f"  ERRO: {e}", exc_info=True)

        log.info(f"  Aguardando {SLEEP_SECONDS}s...\n")
        time.sleep(SLEEP_SECONDS)


if __name__ == "__main__":
    run()
