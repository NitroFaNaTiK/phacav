# file: phacav/atmosphere_generator.py

import numpy as np
import matplotlib.pyplot as plt
import os


def generate_wind_field(shape=(512, 1024), intensity=1.0) -> np.ndarray:
    height, width = shape
    wind_field = np.zeros((height, width, 3), dtype=np.float32)

    for y in range(height):
        lat = 1 - 2 * y / height
        direction = np.sign(lat) if abs(lat) > 0.33 else -np.sign(lat)
        for x in range(width):
            wind_field[y, x, :] = [lat, direction, intensity * abs(np.cos(lat * np.pi / 2))]
    return wind_field


def save_wind_field_quiver(wind_field: np.ndarray, path: str = "data/wind_vector_field.png"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    plt.figure(figsize=(10, 5))
    step = 30
    Y, X = np.mgrid[0:wind_field.shape[0]:step, 0:wind_field.shape[1]:step]
    U = wind_field[::step, ::step, 0]
    V = wind_field[::step, ::step, 1]
    plt.quiver(X, Y, V, -U, pivot="middle", scale=25)
    plt.title("Champ de vent vectoriel (Zonal Circulation)")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def show_wind_field(wind_field: np.ndarray):
    plt.figure(figsize=(10, 5))
    step = 30
    Y, X = np.mgrid[0:wind_field.shape[0]:step, 0:wind_field.shape[1]:step]
    U = wind_field[::step, ::step, 0]
    V = wind_field[::step, ::step, 1]
    plt.quiver(X, Y, V, -U, pivot="middle", scale=25)
    plt.title("Champ de vent vectoriel (Zonal Circulation)")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    wind = generate_wind_field()
    save_wind_field_quiver(wind)
    np.save("data/wind_field.npy", wind)  # ✅ Sauvegarde pour humidity_generator
    print("✅ Champ de vent sauvegardé dans 'data/wind_field.npy' et 'wind_vector_field.png'")


__all__ = [
    "generate_wind_field",
    "save_wind_field_quiver",
    "show_wind_field"
]
