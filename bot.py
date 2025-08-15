import os, time, datetime as dt
from dotenv import load_dotenv
import ccxt

load_dotenv()
symbols = [s.strip() for s in os.getenv("SYMBOLS","BTC/USDT").split(",")]
interval = int(os.getenv("INTERVAL_MINUTES","30"))

ex = ccxt.binance({
    "apiKey": os.getenv("BINANCE_KEY"),
    "secret": os.getenv("BINANCE_SECRET"),
    "enableRateLimit": True,
})
# Testnet
ex.set_sandbox_mode(True)

def run_once():
    now = dt.datetime.utcnow().isoformat()
    for sym in symbols:
        ticker = ex.fetch_ticker(sym)
        print(f"[{now}] {sym} last={ticker['last']} bid={ticker['bid']} ask={ticker['ask']}")
    # TODO: ici tu branches tes signaux (MA/RSI) et paper-trades

if __name__ == "__main__":
    while True:
        try:
            run_once()
        except Exception as e:
            print("ERROR:", e)
        # dors jusqu'à la prochaine bougie 30 min
        time.sleep(interval * 60)
