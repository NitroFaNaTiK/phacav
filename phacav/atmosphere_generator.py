# file: phacav/atmosphere_generator.py

"""
Module pour générer et visualiser un champ de vent atmosphérique simulé.
"""

import os
import numpy as np
import matplotlib.pyplot as plt


def generate_wind_field(shape=(512, 1024), intensity=1.0) -> np.ndarray:
    """
    Génère un champ de vent 3D basé sur la latitude.

    Args:
        shape (tuple): Dimensions du champ (hauteur, largeur)
        intensity (float): Intensité maximale du vent

    Returns:
        np.ndarray: Champ de vent (hauteur, largeur, 3)
    """
    height, width = shape
    wind_field = np.zeros((height, width, 3), dtype=np.float32)

    for y in range(height):
        lat = 1 - 2 * y / height
        direction = np.sign(lat) if abs(lat) > 0.33 else -np.sign(lat)
        for x in range(width):
            wind_field[y, x, :] = [lat, direction, intensity * abs(np.cos(lat * np.pi / 2))]

    return wind_field


def save_wind_field_quiver(wind_field: np.ndarray, path: str = "data/wind_vector_field.png") -> None:
    """
    Sauvegarde une visualisation vectorielle du champ de vent.

    Args:
        wind_field (np.ndarray): Champ de vent généré
        path (str): Chemin de sauvegarde de l'image
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    plt.figure(figsize=(10, 5))
    step = 30
    y_grid, x_grid = np.mgrid[0:wind_field.shape[0]:step, 0:wind_field.shape[1]:step]
    u_grid = wind_field[::step, ::step, 0]
    v_grid = wind_field[::step, ::step, 1]

    plt.quiver(x_grid, y_grid, v_grid, -u_grid, pivot="middle", scale=25)
    plt.title("Champ de vent vectoriel (Zonal Circulation)")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def show_wind_field(wind_field: np.ndarray) -> None:
    """
    Affiche une visualisation vectorielle du champ de vent.

    Args:
        wind_field (np.ndarray): Champ de vent généré
    """
    plt.figure(figsize=(10, 5))
    step = 30
    y_grid, x_grid = np.mgrid[0:wind_field.shape[0]:step, 0:wind_field.shape[1]:step]
    u_grid = wind_field[::step, ::step, 0]
    v_grid = wind_field[::step, ::step, 1]

    plt.quiver(x_grid, y_grid, v_grid, -u_grid, pivot="middle", scale=25)
    plt.title("Champ de vent vectoriel (Zonal Circulation)")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    wind = generate_wind_field()
    save_wind_field_quiver(wind)
    np.save("data/wind_field.npy", wind)
    print("✅ Champ de vent sauvegardé dans 'data/wind_field.npy' et 'wind_vector_field.png'")


__all__ = [
    "generate_wind_field",
    "save_wind_field_quiver",
    "show_wind_field"
]
