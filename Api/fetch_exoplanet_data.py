# file: src/fetch_exoplanet_data.py

import requests
import pandas as pd
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)

# URL de la requête TAP à l'API NASA Exoplanet Archive
API_URL = (
    "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?"
    "query=SELECT+pl_name,hostname,st_teff,st_rad,st_mass,sy_dist+"
    "FROM+ps+WHERE+hostname='TRAPPIST-1'&format=json"
)


def fetch_data(url: str) -> pd.DataFrame:
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if isinstance(data, dict) and "data" in data and "metadata" in data:
            columns = [col["name"] for col in data["metadata"]]
            return pd.DataFrame(data["data"], columns=columns)
        elif isinstance(data, list):
            return pd.DataFrame(data)
        else:
            raise ValueError(f"Format JSON inattendu : {data}")

    except Exception as e:
        raise SystemExit(f"Erreur de traitement des données : {e}")


def save_data(df: pd.DataFrame, json_path: str, csv_path: str) -> None:
    df.to_json(json_path, orient="records", indent=2)
    df.to_csv(csv_path, index=False)


if __name__ == "__main__":
    df = fetch_data(API_URL)
    logging.info("Aperçu des données :\n%s", df.head())
    save_data(df, "data/exoplanets_trappist.json", "data/exoplanets_trappist.csv")
