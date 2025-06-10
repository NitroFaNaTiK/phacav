# file: phacav/data_loader.py

import pandas as pd
import os

def load_planet_data(json_path: str) -> pd.DataFrame:
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Fichier introuvable : {json_path}")

    df = pd.read_json(json_path)

    required_columns = ["pl_name", "hostname", "st_teff", "st_rad", "st_mass", "sy_dist"]
    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Colonne manquante dans les données : {col}")

    return df

if __name__ == "__main__":
    df = load_planet_data("data/exoplanets_trappist.json")
    print(df.head())