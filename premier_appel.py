import requests
import json

url = "https://api.energidataservice.dk/dataset/DayAheadPrices"

parametres = {
    "limit": 8,
    "filter": json.dumps({"PriceArea": ["DK1"]}),
    "sort": "TimeUTC desc",
}

reponse = requests.get(url, params=parametres, timeout=20)

print(reponse.status_code)

donnees = reponse.json()
for ligne in donnees["records"]:
    print(ligne["TimeDK"], ligne["PriceArea"], ligne["DayAheadPriceEUR"])