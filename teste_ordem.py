"""
Teste de ordem manual na Bybit Testnet
"""
from pybit.unified_trading import HTTP
from config import API_KEY, API_SECRET, SYMBOL, TESTNET

session = HTTP(testnet=TESTNET, api_key=API_KEY, api_secret=API_SECRET)

# Pega preco atual
resp = session.get_kline(category="linear", symbol=SYMBOL, interval="1", limit=1)
price = float(resp["result"]["list"][0][4])
print(f"Preco atual: {price}")

# Calcula SL e TP
sl = round(price * 0.985, 1)
tp = round(price * 1.030, 1)

print(f"Enviando ordem de COMPRA...")
print(f"SL: {sl} | TP: {tp}")

try:
    resp = session.place_order(
        category="linear",
        symbol=SYMBOL,
        side="Buy",
        orderType="Market",
        qty="0.001",
        stopLoss=str(sl),
        takeProfit=str(tp),
        timeInForce="GoodTillCancel",
    )
    print(f"SUCESSO! Ordem enviada:")
    print(resp["result"])
except Exception as e:
    print(f"ERRO: {e}")
