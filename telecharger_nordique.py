import os
import pandas as pd
from dotenv import load_dotenv
from entsoe import EntsoePandasClient

load_dotenv()
client = EntsoePandasClient(api_key=os.getenv("ENTSOE_API_KEY"))

zones = ["DK_1", "DK_2", "SE_1", "SE_2", "SE_3", "SE_4",
         "NO_1", "NO_2", "NO_3", "NO_4", "NO_5", "FI"]

debut = pd.Timestamp("2025-12-01", tz="UTC")
fin = pd.Timestamp("2026-12-01", tz="UTC")

prix = {}
for zone in zones:
    print(f"Téléchargement de {zone}...")
    serie = client.query_day_ahead_prices(zone, start=debut, end=fin)
    prix[zone] = serie.tz_convert("UTC")

df = pd.DataFrame(prix)
df.index.name = "time_utc"
df.to_csv("prix_nordiques.csv")

print(df.tail())
print(f"{len(df)} quarts d'heure, {len(df.columns)} zones")