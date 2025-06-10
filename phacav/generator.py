"""
Génération procédurale :
- Carte d'altitude en nuances de gris (512x1024)
- Carte de nuages (bruit clair semi-aléatoire)
"""

import numpy as np
from PIL import Image
from noise import pnoise2


WIDTH = 1024
HEIGHT = 512


def generate_altitude_map(width: int = WIDTH, height: int = HEIGHT) -> Image.Image:
    """Génère une image de relief procédural en Perlin fractal"""
    scale = 100.0  # plus petit = plus zoomé
    octaves = 6
    persistence = 0.5
    lacunarity = 2.0

    img_array = np.zeros((height, width))

    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            val = pnoise2(nx * scale, ny * scale,
                          octaves=octaves,
                          persistence=persistence,
                          lacunarity=lacunarity,
                          repeatx=width,
                          repeaty=height,
                          base=42)
            # Normaliser entre 0 et 255
            img_array[y][x] = int((val + 0.5) * 255)

    return Image.fromarray(img_array.astype(np.uint8), "L")


def generate_cloud_map(width: int = WIDTH, height: int = HEIGHT) -> Image.Image:
    """Génère une image de nuages en blanc/gris flouté (bruit doux)"""
    img_array = np.zeros((height, width))

    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            val = pnoise2(nx * 8.0, ny * 8.0, octaves=3, base=1337)
            brightness = int((val + 0.6) * 200)  # plus clair
            brightness = max(0, min(255, brightness))
            img_array[y][x] = brightness

    return Image.fromarray(img_array.astype(np.uint8), "L")


if __name__ == "__main__":
    print("🏔 Génération de l'altitude...")
    alt = generate_altitude_map()
    alt.save("data/altitude_map.png")
    print("✅ altitude_map.png générée")

    print("☁️ Génération des nuages...")
    clouds = generate_cloud_map()
    clouds.save("data/cloud_map.png")
    print("✅ cloud_map.png générée")
