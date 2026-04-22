from binance.client import Client

def get_client():
    client = Client("test", "test")

    # 👇 FORCE testnet endpoint
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client