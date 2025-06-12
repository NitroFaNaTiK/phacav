# file: phacav/hydrosphere_generator.py

import numpy as np
import matplotlib.pyplot as plt
import os

def generate_water_mask(altitude_map: np.ndarray, sea_level: float = 0.5) -> np.ndarray:
    return altitude_map < sea_level

def save_water_mask_image(water_mask: np.ndarray, path: str = "data/water_mask.png"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img = np.where(water_mask, 1.0, 0.0)  # 1 = eau, 0 = terre
    plt.imsave(path, img, cmap="Blues")

def show_water_mask(water_mask: np.ndarray):
    img = np.where(water_mask, 1.0, 0.0)
    plt.imshow(img, cmap="Blues", origin="lower")
    plt.title("Répartition de l'eau (Hydrosphère)")
    cbar = plt.colorbar(label="Présence d'eau")
    cbar.set_ticks([0, 1])
    cbar.set_ticklabels(['Terre', 'Eau'])
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    altitude = np.load("data/altitude_map.npy")
    mask = generate_water_mask(altitude, sea_level=0.5)
    save_water_mask_image(mask)
    show_water_mask(mask)
    print("Water mask saved in 'data/water_mask.png'")
