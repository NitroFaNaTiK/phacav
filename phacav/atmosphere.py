"""
Étape 5 – Simulation atmosphérique (vents, cellules de convection)
"""

import numpy as np
from PIL import Image

# Dimensions de la carte
WIDTH = 1024
HEIGHT = 512

def generate_zonal_wind_map(height: int = HEIGHT) -> np.ndarray:
    """Retourne une map zonale simple (Hadley/Ferrel/Polaire)"""
    wind_map = np.zeros((height, 3))  # (latitude, direction, intensité)

    for lat in range(height):
        # latitude en degrés (-90 à +90)
        latitude = 180 * (lat / height) - 90

        if -30 <= latitude <= 30:
            direction = 1  # Est (Hadley)
        elif -60 <= latitude < -30 or 30 < latitude <= 60:
            direction = -1  # Ouest (Ferrel)
        else:
            direction = 1  # Est (Polaire)

        intensity = np.cos(np.radians(latitude)) ** 2
        wind_map[lat] = [latitude, direction, intensity]

    return wind_map


def export_vector_map(wind_map: np.ndarray, width: int = WIDTH) -> Image.Image:
    """Convertit la map des vents en image RGB"""
    img = Image.new("RGB", (width, wind_map.shape[0]))
    for y, (_, direction, intensity) in enumerate(wind_map):
        r = int(127 + 127 * direction)      # Est ↔ Ouest
        g = 0
        b = int(255 * intensity)            # intensité
        for x in range(width):
            img.putpixel((x, y), (r, g, b))
    return img

if __name__ == "__main__":
    print("💨 Génération de la carte des vents (modèle zonal)")
    wind_data = generate_zonal_wind_map()
    image = export_vector_map(wind_data)
    image.save("data/wind_vector_map.png")
    print("✅ Image enregistrée : data/wind_vector_map.png")
