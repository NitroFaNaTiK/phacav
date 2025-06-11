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


def generate_cloud_map(width=WIDTH, height=HEIGHT) -> Image.Image:
    """
    Génère une carte de nuages floue, en niveaux de gris (blanc = plus dense).
    Utilise un bruit simple, lissé, pour ressembler à des nappes de brume.
    """
    img_array = np.zeros((height, width), dtype=np.float32)
    scale = 4.0
    base = 1337

    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            val = pnoise2(
                nx * scale,
                ny * scale,
                octaves=3,
                persistence=0.5,
                lacunarity=2.0,
                repeatx=width,
                repeaty=height,
                base=base
            )
            img_array[y, x] = val

    normalized = (img_array + 0.6) * 200
    clipped = np.clip(normalized, 0, 255).astype(np.uint8)
    return Image.fromarray(clipped, mode="L")


# Alias pour respecter le nom attendu dans main.py
generate_altitude_map = generate_fractal_perlin_altitude_map

__all__ = ["generate_altitude_map", "generate_cloud_map"]
