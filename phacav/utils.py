"""
phacav/utils.py

Fonctions utilitaires partagées par plusieurs modules de PHACAV.
"""

import json

def load_planet_data(json_path: str, planet_name: str = "TRAPPIST-1 e") -> dict:
    """
    Charge depuis un fichier JSON les données de la planète spécifiée.
    """
    with open(json_path, encoding="utf-8") as f:
        dataset = json.load(f)
    for entry in dataset:
        if entry["pl_name"] == planet_name:
            return entry
    raise ValueError(f"Planète {planet_name} introuvable dans {json_path}")
