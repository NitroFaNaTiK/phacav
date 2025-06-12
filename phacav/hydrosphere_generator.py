# file: phacav/hydrosphere_generator.py

"""
Module de génération de la carte de l'hydrosphère à partir de l'altitude.
"""

import os
import numpy as np
import matplotlib.pyplot as plt


def generate_water_mask(altitude_map: np.ndarray, sea_level: float = 0.5) -> np.ndarray:
    """
    Génère un masque binaire où True indique la présence d'eau (altitude < niveau de mer).

    Args:
        altitude_map (np.ndarray): Carte d'altitude
        sea_level (float): Niveau de la mer (entre 0 et 1)

    Returns:
        np.ndarray: Masque binaire de présence d'eau
    """
    return altitude_map < sea_level


def save_water_mask_image(water_mask: np.ndarray, path: str = "data/water_mask.png") -> None:
    """
    Sauvegarde l'image du masque d'eau.

    Args:
        water_mask (np.ndarray): Masque binaire de l'eau
        path (str): Chemin du fichier PNG à sauvegarder
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img = np.where(water_mask, 1.0, 0.0)
    plt.imsave(path, img, cmap="Blues")


def show_water_mask(water_mask: np.ndarray) -> None:
    """
    Affiche la carte de l'hydrosphère avec une légende visuelle.

    Args:
        water_mask (np.ndarray): Masque binaire de l'eau
    """
    img = np.where(water_mask, 1.0, 0.0)
    plt.imshow(img, cmap="Blues", origin="lower")
    plt.title("Répartition de l'eau (Hydrosphère)")
    cbar = plt.colorbar(label="Présence d'eau")
    cbar.set_ticks([0, 1])
    cbar.set_ticklabels(["Terre", "Eau"])
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    ALT_PATH = "data/altitude_map.npy"
    MASK_IMG_PATH = "data/water_mask.png"

    altitude = np.load(ALT_PATH)
    mask = generate_water_mask(altitude, sea_level=0.5)
    save_water_mask_image(mask, path=MASK_IMG_PATH)
    show_water_mask(mask)
    print("Water mask saved in 'data/water_mask.png'")
