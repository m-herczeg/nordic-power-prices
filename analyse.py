import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("prix_dk.csv", parse_dates=["TimeDK"])

df["date"] = df["TimeDK"].dt.date

prix_jour = df.pivot_table(index="date", columns="PriceArea", values="DayAheadPriceEUR", aggfunc="mean")

print(prix_jour.head())
print(prix_jour.describe().round(1))

prix_jour.plot(figsize=(11, 5))
plt.title("Prix day-ahead moyen par jour, Danemark (sept.-nov. 2026)")
plt.ylabel("EUR/MWh")
plt.xlabel("")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("prix_journaliers.png")
plt.show()