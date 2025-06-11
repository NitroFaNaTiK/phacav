# file: phacav/temperature_generator.py

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os

STEFAN_BOLTZMANN = 5.670374419e-8

def calculate_equilibrium_temperature(luminosity: float, distance: float, albedo: float = 0.306) -> float:
    return ((luminosity * (1 - albedo)) / (16 * np.pi * STEFAN_BOLTZMANN * distance ** 2)) ** 0.25

def generate_temperature_map(height: int = 512, width: int = 1024, teq: float = 255.0) -> np.ndarray:
    temperature_map = np.zeros((height, width))
    for y in range(height):
        latitude = 1 - 2 * y / height  # 1 au pôle nord, -1 au pôle sud
        temp = teq * np.cos(latitude * np.pi / 2)
        temperature_map[y, :] = temp
    return temperature_map

def save_temperature_map_image(temperature_map: np.ndarray, path: str = "data/temperature_map.png"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    normed = (temperature_map - temperature_map.min()) / (temperature_map.max() - temperature_map.min())
    image = (normed * 255).astype(np.uint8)
    plt.imsave(path, image, cmap="inferno")

def show_temperature_map(temp_map: np.ndarray):
    plt.imshow(temp_map, cmap="plasma", origin="lower")
    plt.title("Aperçu de la carte de température")
    plt.colorbar(label="Température (K)")
    plt.show()

def save_temperature_image(temp_map: np.ndarray, path="data/temperature_map_pil.png"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    normed = (temp_map - temp_map.min()) / (temp_map.max() - temp_map.min())
    image = Image.fromarray((normed * 255).astype(np.uint8))
    image.save(path)

if __name__ == "__main__":
    L_star = 0.0005  # Luminosité relative du Soleil (TRAPPIST-1)
    distance = 0.03  # Distance planète-étoile en UA (ex : TRAPPIST-1e)
    T_eq = calculate_equilibrium_temperature(L_star * 3.828e26, distance * 1.496e11)

    temperature = generate_temperature_map(teq=T_eq)
    save_temperature_map_image(temperature, "data/temperature_map.png")
    save_temperature_image(temperature, "data/temperature_map_pil.png")
    show_temperature_map(temperature)
    print("Carte de température sauvegardée et affichée.")
