# file: phacav/terrain_generator.py

import numpy as np
import json
from noise import pnoise2
from PIL import Image
import os
import matplotlib.pyplot as plt

def load_star_parameters(json_path: str):
    with open(json_path, "r") as f:
        data = json.load(f)

    # Moyenne sur les valeurs non-nulles
    stars = [entry for entry in data if entry["st_rad"] and entry["st_mass"] and entry["st_teff"]]
    if not stars:
        raise ValueError("Aucune donnée valide trouvée.")

    avg_mass = np.mean([star["st_mass"] for star in stars])
    avg_radius = np.mean([star["st_rad"] for star in stars])
    avg_temp = np.mean([star["st_teff"] for star in stars])

    return avg_mass, avg_radius, avg_temp

def generate_altitude_map(width=1024, height=512, scale=5.0, octaves=6, persistence=0.5, lacunarity=2.0, seed=0):
    altitude_map = np.zeros((height, width))
    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            value = pnoise2(nx * scale, ny * scale,
                            octaves=octaves,
                            persistence=persistence,
                            lacunarity=lacunarity,
                            repeatx=width,
                            repeaty=height,
                            base=seed)
            altitude_map[y][x] = value
    altitude_map = (altitude_map - altitude_map.min()) / (altitude_map.max() - altitude_map.min())
    altitude_map[:, -1] = altitude_map[:, 0]  # Projection sphérique
    return altitude_map

def save_altitude_image(altitude_map: np.ndarray, path="data/altitude_map.png"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    image = Image.fromarray((altitude_map * 255).astype(np.uint8), mode="L")
    image.save(path)

def save_altitude_matrix(altitude_map: np.ndarray, path="data/altitude_map.npy"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    np.save(path, altitude_map)

def plot_altitude_map(altitude_map: np.ndarray):
    plt.imshow(altitude_map, cmap="gray")
    plt.title("Aperçu de la carte d'altitude")
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    mass, radius, temp = load_star_parameters("data/exoplanets_trappist.json")

    scale = 4.0 + radius * 10
    octaves = int(4 + min(mass * 10, 5))
    seed = int(temp) % 100

    altitude = generate_altitude_map(scale=scale, octaves=octaves, seed=seed)
    save_altitude_image(altitude)
    save_altitude_matrix(altitude)
    plot_altitude_map(altitude)
