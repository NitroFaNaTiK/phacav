# file: phacav/temperature_generator.py

"""
Module de génération de la carte de température d'une exoplanète.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

STEFAN_BOLTZMANN = 5.670374419e-8


def calculate_equilibrium_temperature(
    luminosity: float, distance: float, albedo: float = 0.306
) -> float:
    """
    Calcule la température d'équilibre en Kelvin.

    Args:
        luminosity (float): Luminosité de l'étoile (en Watts)
        distance (float): Distance planète-étoile (en mètres)
        albedo (float): Pouvoir réfléchissant de la planète

    Returns:
        float: Température d'équilibre (en Kelvin)
    """
    return ((luminosity * (1 - albedo)) / (16 * np.pi * STEFAN_BOLTZMANN * distance**2)) ** 0.25


def generate_temperature_map(height: int = 512, width: int = 1024, teq: float = 255.0) -> np.ndarray:
    """
    Génère une carte de température suivant la latitude.

    Args:
        height (int): Hauteur de la grille
        width (int): Largeur de la grille
        teq (float): Température équatoriale de base

    Returns:
        np.ndarray: Carte de température (K)
    """
    temperature_map = np.zeros((height, width))
    for y in range(height):
        latitude = 1 - 2 * y / height
        temp = teq * np.cos(latitude * np.pi / 2)
        temperature_map[y, :] = temp
    return temperature_map


def save_temperature_map_image(temperature_map: np.ndarray, path: str = "data/temperature_map.png") -> None:
    """
    Sauvegarde la carte de température en image matplotlib.

    Args:
        temperature_map (np.ndarray): Carte de température
        path (str): Chemin de sauvegarde
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    normed = (temperature_map - temperature_map.min()) / (temperature_map.max() - temperature_map.min())
    image = (normed * 255).astype(np.uint8)
    plt.imsave(path, image, cmap="inferno")


def save_temperature_image(temp_map: np.ndarray, path: str = "data/temperature_map_pil.png") -> None:
    """
    Sauvegarde la carte de température avec PIL.

    Args:
        temp_map (np.ndarray): Carte de température
        path (str): Chemin de sauvegarde
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    normed = (temp_map - temp_map.min()) / (temp_map.max() - temp_map.min())
    image = Image.fromarray((normed * 255).astype(np.uint8))
    image.save(path)


def show_temperature_map(temp_map: np.ndarray) -> None:
    """
    Affiche la carte de température.

    Args:
        temp_map (np.ndarray): Carte de température
    """
    plt.imshow(temp_map, cmap="plasma", origin="lower")
    plt.title("Aperçu de la carte de température")
    plt.colorbar(label="Température (K)")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    L_star = 0.0005  # Luminosité relative de TRAPPIST-1
    distance = 0.03  # en unités astronomiques

    T_eq = calculate_equilibrium_temperature(L_star * 3.828e26, distance * 1.496e11)

    temperature = generate_temperature_map(teq=T_eq)
    save_temperature_map_image(temperature)
    save_temperature_image(temperature)
    show_temperature_map(temperature)
    np.save("data/temperature_map.npy", temperature)
    print("Carte de température générée, sauvegardée et affichée.")
