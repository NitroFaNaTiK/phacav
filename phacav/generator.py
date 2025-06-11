"""
Génération procédurale :
- Carte d'altitude en nuances de gris (512x1024)
- Carte de nuages (bruit clair semi-aléatoire)
"""

import os
import numpy as np
from PIL import Image
from noise import pnoise2

WIDTH = 1024
HEIGHT = 512


def generate_fractal_perlin_altitude_map(width=WIDTH, height=HEIGHT, seed=42):
    """
    Génère une carte d'altitude crédible en Perlin fractal
    avec projection sphérique continue.
    """
    scale = 3.0
    octaves = 6
    persistence = 0.5
    lacunarity = 2.0

    altitude_map = np.zeros((height, width), dtype=np.float32)

    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            elevation = pnoise2(
                nx * scale,
                ny * scale,
                octaves=octaves,
                persistence=persistence,
                lacunarity=lacunarity,
                repeatx=width,
                repeaty=height,
                base=seed
            )
            altitude_map[y][x] = elevation

    # Normalisation entre 0 et 255
    min_val = altitude_map.min()
    max_val = altitude_map.max()
    norm_map = (altitude_map - min_val) / (max_val - min_val)
    img_array = (norm_map * 255).astype(np.uint8)

    os.makedirs("data", exist_ok=True)
    Image.fromarray(img_array, mode="L").save("data/altitude_map.png")
    return Image.fromarray(img_array, mode="L")


def generate_cloud_map(
    width=WIDTH,
    height=HEIGHT,
    humid_path: str = "data/humidity_map.png",
    altitude_path: str = "data/altitude_map.png",
    output_path: str = "data/cloud_map.png"
) -> Image.Image:
    """
    Génère une carte de nuages plus réaliste, influencée par l’humidité et l’altitude.
    Blanc = plus de nuages.
    """
    # Charger humidité et altitude (normalisées 0–1)
    humidity = np.array(Image.open(humid_path).convert("L"), dtype=np.float32) / 255.0
    altitude = np.array(Image.open(altitude_path).convert("L"), dtype=np.float32) / 255.0

    # Générer du bruit de base (variabilité)
    noise_layer = np.zeros((height, width), dtype=np.float32)
    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            noise = pnoise2(
                nx * 6.0,
                ny * 6.0,
                octaves=4,
                persistence=0.5,
                lacunarity=2.0,
                repeatx=width,
                repeaty=height,
                base=999
            )
            noise_layer[y, x] = noise

    # Combiner les trois composantes
    # + humidité favorise les nuages
    # + bruit ajoute de la variété
    # - altitude les diminue
    combined = humidity + noise_layer * 0.3 - altitude * 0.5

    # Normalisation et conversion en image
    norm = (combined - combined.min()) / (combined.max() - combined.min())
    cloud_img = (norm * 255).astype(np.uint8)

    os.makedirs("data", exist_ok=True)
    result = Image.fromarray(cloud_img, mode="L")
    result.save(output_path)
    print(f"✅ Cloud map réaliste générée : {output_path}")
    return result


# Alias pour respecter le nom attendu dans main.py
generate_altitude_map = generate_fractal_perlin_altitude_map

__all__ = ["generate_altitude_map", "generate_cloud_map"]
