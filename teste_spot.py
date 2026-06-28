"""
Teste de ordem SPOT - usando quoteQty (valor em USDT)
"""
from pybit.unified_trading import HTTP
from config import API_KEY, API_SECRET, SYMBOL, TESTNET

session = HTTP(testnet=TESTNET, api_key=API_KEY, api_secret=API_SECRET)

# Pega preco atual
resp = session.get_kline(category="spot", symbol=SYMBOL, interval="1", limit=1)
price = float(resp["result"]["list"][0][4])
print(f"Preco atual (Spot): {price}")

# Tenta com marketUnit quoteQty (valor em USDT diretamente)
print(f"Enviando ordem de COMPRA de 100 USDT em BTC...")

try:
    resp = session.place_order(
        category="spot",
        symbol=SYMBOL,
        side="Buy",
        orderType="Market",
        qty="100",
        marketUnit="quoteCoin",  # qty em USDT
    )
    print(f"SUCESSO! Ordem enviada:")
    print(resp["result"])
except Exception as e:
    print(f"ERRO: {e}")
