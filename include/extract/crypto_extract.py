import requests
import pandas as pd

def extract_crypto_data():
    try:
        url = "https://api.coingecko.com/api/v3/coins/markets"
        params = {
            "vs_currency": "usd",
            "ids": "bitcoin,ethereum,solana",
            "order": "market_cap_desc",
            "per_page": 3,
            "page": 1,
            "sparkline": False
    }

        response = requests.get(url, params=params)

        response.raise_for_status()

        data = response.json()

        df = pd.DataFrame(data)

        df.to_csv("/tmp/crypto_raw.csv", index=False)

        print("Extract completed")

    except Exception as e:
        print(f"Extract failed: {e}")
        raise