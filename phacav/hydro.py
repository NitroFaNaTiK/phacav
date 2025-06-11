"""
hydro.py – Étape 4 : Détection des zones émergées et immergées selon l'altitude.
Génère une carte binaire Terre/Mer (0=Terre, 255=Eau).
"""

import os
import numpy as np
from PIL import Image

WIDTH = 1024
HEIGHT = 512
DATA_DIR = "data"


def compute_hydrosphere_map(
    altitude_path: str = f"{DATA_DIR}/altitude_map.png",
    sea_level: float = 0.5,
    output_path: str = f"{DATA_DIR}/hydrosphere_map.png"
) -> Image.Image:
    """
    Génère une carte binaire Terre/Mer à partir de la carte d'altitude.
    Altitude < sea_level => Eau (255), sinon Terre (0).
    """
    img = Image.open(altitude_path).convert("L")
    arr = np.array(img).astype(np.float32) / 255.0

    binary_map = np.where(arr < sea_level, 255, 0).astype(np.uint8)

    result = Image.fromarray(binary_map, mode="L")
    os.makedirs(DATA_DIR, exist_ok=True)
    result.save(output_path)
    print(f"✅ Carte hydrosphère générée : {output_path}")
    return result
