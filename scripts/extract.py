"""Extract: pull daily weather data for a few Canadian cities from the Open-Meteo API."""
import json
import os
from datetime import date

import requests

CITIES = {
    "Toronto": (43.6532, -79.3832),
    "Vancouver": (49.2827, -123.1207),
    "Montreal": (45.5019, -73.5674),
    "Calgary": (51.0447, -114.0719),
    "Ottawa": (45.4215, -75.6972),
}

BRONZE_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "bronze")


def fetch_city(city, lat, lon):
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum"
        "&timezone=America%2FToronto&past_days=30"
    )
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    data["city"] = city
    return data


def main():
    os.makedirs(BRONZE_DIR, exist_ok=True)
    records = [fetch_city(city, lat, lon) for city, (lat, lon) in CITIES.items()]
    out_path = os.path.join(BRONZE_DIR, f"weather_{date.today().isoformat()}.json")
    with open(out_path, "w") as f:
        json.dump(records, f)
    print(f"Wrote {len(records)} city records to {out_path}")


if __name__ == "__main__":
    main()
