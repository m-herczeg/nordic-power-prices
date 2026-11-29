# Nordic Power Prices

Python analysis of one year of day-ahead electricity prices (December 2025 - November 2026)
for the 12 Nordic bidding zones, downloaded from the ENTSO-E Transparency Platform.

## What it does

- Downloads 15-minute day-ahead prices for DK1-2, SE1-4, NO1-5 and FI through the ENTSO-E API
- Handles time zones explicitly: all data is stored in UTC, and local time is only used for the hourly profile
- Compares average prices across zones, measures negative prices and area price spreads,
  and builds the average intraday price profile

## Key findings

### 1. A strong north-south price gradient

![Average price by zone](prix_moyens_zones.png)

Average prices range from 33 EUR/MWh in NO4 to 122 EUR/MWh in DK2. The north has large hydro
and wind output for few consumers, while the south consumes more and is coupled to continental
Europe. When transmission lines are congested, prices separate.

### 2. Area spreads are large, seasonal and fat-tailed

![Daily average area spreads](ecarts_zones.png)

SE4 is on average 25 EUR/MWh above SE3, and SE3 35 EUR/MWh above SE1. Spreads widen sharply
in autumn, and SE4-SE3 reached 563 EUR/MWh in a single quarter-hour. DK1-NO2 averages only
4 EUR/MWh but swings both ways (-141 to +571), driven by Danish wind versus Norwegian hydro.
This is the risk that EPAD contracts are designed to hedge.

### 3. Negative prices follow wind, not hydro

DK1 has the highest share of negative quarter-hours (2.4 %), while NO3 and NO5, dominated
by reservoir hydro, almost never go negative: hydro producers can hold water back when
prices fall.

### 4. The intraday profile shows the value of flexibility

![Average hourly profile](profil_horaire.png)

Prices peak around 7-8 am and 6-8 pm and dip at midday with solar output. DK1 shows a
100 EUR/MWh gap between 1 pm and 7 pm on average, while hydro-based NO2 is much flatter.
This gap is the value captured by batteries, flexible hydro and intraday trading.

## Data notes

- The day-ahead market moved to 15-minute resolution in October 2025.
- On daylight saving days, a local day has 23 or 25 hours: all calculations use UTC.
- Since the Nordic flow-based market coupling went live in late 2024, neighbouring zones
  rarely have exactly equal prices, so the share of time with a non-zero spread overstates
  congestion. A threshold (e.g. 5 EUR/MWh) gives a more meaningful measure.

## How to run

1. Request free API access on the ENTSO-E Transparency Platform and generate a token.
2. Create a `.env` file in the project folder containing `ENTSOE_API_KEY=your_token`
   (the file is excluded from Git).
3. Then:

```
pip install -r requirements.txt
python telecharger_nordique.py
python analyse_nordique.py
```

## About

Former CME futures and options trader (2 years) and MSc Finance student at
Université des Antilles, available from February 2027 for roles in trading,
risk control or middle office in the Nordics.