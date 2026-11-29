import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("prix_nordiques.csv", index_col="time_utc", parse_dates=True)

# 1. Prix moyen par zone
moyennes = df.mean().sort_values()
print("Prix moyen sur un an (EUR/MWh) :")
print(moyennes.round(1))

moyennes.plot(kind="bar", figsize=(10, 5), color="steelblue")
plt.title("Prix day-ahead moyen par zone nordique (déc. 2025 - nov. 2026)")
plt.ylabel("EUR/MWh")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("prix_moyens_zones.png")
plt.show()

# 2. Prix négatifs
part_negative = (df < 0).mean() * 100
print("Part des quarts d'heure à prix négatif (%) :")
print(part_negative.sort_values(ascending=False).round(1))

# 3. Écarts de prix entre zones
ecarts = pd.DataFrame({
    "SE4 - SE3": df["SE_4"] - df["SE_3"],
    "SE3 - SE1": df["SE_3"] - df["SE_1"],
    "DK1 - NO2": df["DK_1"] - df["NO_2"],
})

print("Statistiques des écarts (EUR/MWh) :")
print(ecarts.describe().round(1))

part_ecart = (ecarts.abs() > 0.01).mean() * 100
print("Part du temps avec un écart de prix (%) :")
print(part_ecart.round(1))

ecarts_jour = ecarts.resample("D").mean()
ecarts_jour.plot(figsize=(11, 5))
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Écarts de prix moyens journaliers entre zones")
plt.ylabel("EUR/MWh")
plt.xlabel("")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("ecarts_zones.png")
plt.show()

# 4. Profil horaire moyen
heure_locale = df.index.tz_convert("Europe/Stockholm").hour
profil = df[["DK_1", "SE_3", "NO_2", "FI"]].groupby(heure_locale).mean()
profil.index.name = "heure_locale"

print("Prix moyen par heure de la journée (EUR/MWh) :")
print(profil.round(1))

profil.plot(figsize=(10, 5), marker="o")
plt.title("Profil horaire moyen du prix day-ahead (heure d'Europe centrale)")
plt.xlabel("Heure de la journée")
plt.ylabel("EUR/MWh")
plt.xticks(range(0, 24))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("profil_horaire.png")
plt.show()