# file: phacav/data_loader.py

"""
Module pour charger et valider les données des exoplanètes depuis un fichier JSON.
"""

import os
import pandas as pd


def load_planet_data(json_path: str) -> pd.DataFrame:
    """
    Charge les données planétaires depuis un fichier JSON et valide les colonnes essentielles.

    Args:
        json_path (str): Chemin du fichier JSON contenant les données

    Returns:
        pd.DataFrame: Données chargées sous forme de DataFrame

    Raises:
        FileNotFoundError: Si le fichier n'existe pas
        ValueError: Si des colonnes essentielles sont absentes
    """
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Fichier introuvable : {json_path}")

    df = pd.read_json(json_path)

    required_columns = ["pl_name", "hostname", "st_teff", "st_rad", "st_mass", "sy_dist"]
    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Colonne manquante dans les données : {col}")

    return df


if __name__ == "__main__":
    DATA_PATH = "data/exoplanets_trappist.json"
    planet_data = load_planet_data(DATA_PATH)
    print(planet_data.head())
