# file: phacav/biome_generator.py

import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

biome_labels = {
    0: "Toundra",
    1: "Steppe",
    2: "Forêt tempérée",
    3: "Désert chaud",
    4: "Savane",
    5: "Jungle"
}

biome_colors = {
    0: (240, 248, 255),  # Toundra - AliceBlue
    1: (189, 183, 107),  # Steppe - DarkKhaki
    2: (34, 139, 34),    # Forêt tempérée - ForestGreen
    3: (210, 180, 140),  # Désert chaud - Tan
    4: (154, 205, 50),   # Savane - YellowGreen
    5: (0, 100, 0),      # Jungle - DarkGreen
}

def classify_biome(temperature: float, humidity: float) -> int:
    if temperature > 0.7:
        if humidity > 0.7:
            return 5  # Jungle
        elif humidity > 0.3:
            return 4  # Savane
        else:
            return 3  # Désert chaud
    elif temperature > 0.3:
        if humidity > 0.5:
            return 2  # Forêt tempérée
        else:
            return 1  # Steppe
    else:
        return 0  # Toundra

def generate_biome_map(temperature: np.ndarray, humidity: np.ndarray) -> np.ndarray:
    h, w = temperature.shape
    biome_map = np.zeros((h, w), dtype=np.uint8)

    for i in range(h):
        for j in range(w):
            biome_map[i, j] = classify_biome(temperature[i, j], humidity[i, j])

    return biome_map

def save_biome_map_image(biome_map: np.ndarray, filename: str):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    h, w = biome_map.shape
    img = Image.new("RGB", (w, h))
    pixels = img.load()
    for i in range(h):
        for j in range(w):
            pixels[j, i] = biome_colors[biome_map[i, j]]
    img.save(filename)
def show_biome_map(biome_map: np.ndarray):
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap

    cmap = ListedColormap([
        (240/255, 248/255, 255/255),  # Toundra
        (189/255, 183/255, 107/255),  # Steppe
        (34/255, 139/255, 34/255),    # Forêt tempérée
        (210/255, 180/255, 140/255),  # Désert chaud
        (154/255, 205/255, 50/255),   # Savane
        (0/255, 100/255, 0/255),      # Jungle
    ])

    plt.imshow(biome_map, cmap=cmap)
    plt.title("Carte des biomes")
    plt.colorbar(ticks=range(6), label="Biome ID")
    plt.clim(-0.5, 5.5)
    plt.show()


if __name__ == "__main__":
    temperature = np.load("data/temperature_map.npy")
    humidity = np.load("data/humidity_map.npy")
    biome_map = generate_biome_map(temperature, humidity)
    save_biome_map_image(biome_map, "data/biome_map.png")
    show_biome_map(biome_map)
    print("Biome map saved and displayed in 'data/biome_map.png'")
