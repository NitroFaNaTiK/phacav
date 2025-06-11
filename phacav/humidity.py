"""
humidity.py – Étape 6 (partie humidité) : 
Génère une carte d'humidité en niveaux de gris.
L'humidité est estimée à partir de l'altitude 
et éventuellement d'autres facteurs (future extension).
"""

import os
import numpy as np
from PIL import Image

WIDTH = 1024
HEIGHT = 512
DATA_DIR = "data"


def generate_humidity_map(
    altitude_path: str = f"{DATA_DIR}/altitude_map.png",
    output_path: str = f"{DATA_DIR}/humidity_map.png"
) -> Image.Image:
    """
    Génére une carte d'humidité normalisée (0–255) 
    basée sur l'altitude inverse (altitude basse = plus humide).
    """
    img = Image.open(altitude_path).convert("L")
    alt = np.array(img).astype(np.float32) / 255.0

    # Hypothèse simple : plus c’est bas, plus c’est humide
    humidity = 1.0 - alt

    # Normalisation et conversion
    humidity_img = (humidity * 255).astype(np.uint8)
    humidity_image = Image.fromarray(humidity_img, mode="L")

    os.makedirs(DATA_DIR, exist_ok=True)
    humidity_image.save(output_path)
    print(f"✅ Carte d'humidité générée : {output_path}")
    return humidity_image
