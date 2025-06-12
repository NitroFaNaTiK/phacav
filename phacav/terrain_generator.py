# file: phacav/terrain_generator.py

"""
Module de génération de la carte d'altitude de la planète à partir du bruit de Perlin.
"""

import os
import json
import numpy as np
import matplotlib.pyplot as plt
from noise import pnoise2
from PIL import Image


def load_star_parameters(json_path: str) -> tuple[float, float, float]:
    """
    Charge et moyenne les paramètres stellaires depuis un fichier JSON.

    Args:
        json_path (str): Chemin vers le fichier JSON contenant les exoplanètes

    Returns:
        tuple: Moyennes de masse, rayon, température de l'étoile
    """
    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    stars = [entry for entry in data if entry.get("st_rad") and entry.get("st_mass") and entry.get("st_teff")]
    if not stars:
        raise ValueError("Aucune donnée valide trouvée.")

    avg_mass = np.mean([star["st_mass"] for star in stars])
    avg_radius = np.mean([star["st_rad"] for star in stars])
    avg_temp = np.mean([star["st_teff"] for star in stars])

    return avg_mass, avg_radius, avg_temp


def generate_altitude_map(
    width: int = 1024,
    height: int = 512,
    scale: float = 5.0,
    octaves: int = 6,
    persistence: float = 0.5,
    lacunarity: float = 2.0,
    seed: int = 0
) -> np.ndarray:
    """
    Génère une carte d'altitude en utilisant le bruit de Perlin.

    Returns:
        np.ndarray: Carte d'altitude normalisée
    """
    altitude_map = np.zeros((height, width))
    for y in range(height):
        for x in range(width):
            nx = x / width
            ny = y / height
            value = pnoise2(
                nx * scale,
                ny * scale,
                octaves=octaves,
                persistence=persistence,
                lacunarity=lacunarity,
                repeatx=width,
                repeaty=height,
                base=seed
            )
            altitude_map[y, x] = value

    altitude_map = (altitude_map - altitude_map.min()) / (altitude_map.max() - altitude_map.min())
    altitude_map[:, -1] = altitude_map[:, 0]  # Continuité sphérique
    return altitude_map


def save_altitude_image(altitude_map: np.ndarray, path: str = "data/altitude_map.png") -> None:
    """
    Sauvegarde la carte d'altitude sous forme d'image.

    Args:
        altitude_map (np.ndarray): Carte d'altitude
        path (str): Chemin d'enregistrement
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    image = Image.fromarray((altitude_map * 255).astype(np.uint8), mode="L")
    image.save(path)


def save_altitude_matrix(altitude_map: np.ndarray, path: str = "data/altitude_map.npy") -> None:
    """
    Sauvegarde la carte d'altitude sous forme de fichier .npy.

    Args:
        altitude_map (np.ndarray): Carte d'altitude
        path (str): Chemin d'enregistrement
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    np.save(path, altitude_map)


def plot_altitude_map(altitude_map: np.ndarray) -> None:
    """
    Affiche la carte d'altitude en niveau de gris.

    Args:
        altitude_map (np.ndarray): Carte d'altitude
    """
    plt.imshow(altitude_map, cmap="gray")
    plt.title("Aperçu de la carte d'altitude")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    MASS, RADIUS, TEMP = load_star_parameters("data/exoplanets_trappist.json")

    SCALE = 4.0 + RADIUS * 10
    OCTAVES = int(4 + min(MASS * 10, 5))
    SEED = int(TEMP) % 100

    altitude = generate_altitude_map(scale=SCALE, octaves=OCTAVES, seed=SEED)
    save_altitude_image(altitude)
    save_altitude_matrix(altitude)
    plot_altitude_map(altitude)
