import requests
import json
import pandas as pd

url = "https://api.energidataservice.dk/dataset/DayAheadPrices"

parametres = {
    "start": "2026-09-01",
    "end": "2026-12-01",
    "filter": json.dumps({"PriceArea": ["DK1", "DK2"]}),
    "columns": "TimeDK,PriceArea,DayAheadPriceEUR",
    "sort": "TimeDK asc",
    "limit": 0,
}

reponse = requests.get(url, params=parametres, timeout=60)
print(f"Code de réponse : {reponse.status_code}")

df = pd.DataFrame(reponse.json()["records"])
df["TimeDK"] = pd.to_datetime(df["TimeDK"])

df.to_csv("prix_dk.csv", index=False)

print(df.head())
print(f"Nombre de prix téléchargés : {len(df)}")