import os
import numpy as np
from PIL import Image

DATA_DIR = "data"
WIDTH, HEIGHT = 1024, 512


def load_grayscale(path: str) -> np.ndarray:
    return np.array(Image.open(path).convert("L"), dtype=np.float32) / 255.0


def generate_biome_map(
    temp_path: str = f"{DATA_DIR}/temp_texture.png",
    humid_path: str = f"{DATA_DIR}/humidity_map.png",
    altitude_path: str = f"{DATA_DIR}/altitude_map.png",
    sea_level: float = 0.5,
    output_path: str = f"{DATA_DIR}/biome_map.png",
) -> None:
    temp_map = load_grayscale(temp_path)
    humid_map = load_grayscale(humid_path)
    altitude_map = load_grayscale(altitude_path)

    biome_img = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    for y in range(HEIGHT):
        for x in range(WIDTH):
            alt = altitude_map[y, x]
            temp = temp_map[y, x]
            humid = humid_map[y, x]

            # Eau
            if alt < sea_level:
                depth = alt / sea_level  # 0 (profond) à 1 (peu profond)
                blue = int(60 + 120 * depth)
                biome_img[y, x] = (0, 0, blue)
                continue

            # Ajustement de température selon altitude
            adjusted_temp = temp - alt * 0.4

            # Neige en altitude froide
            if adjusted_temp < 0.15 and alt > 0.8:
                biome_img[y, x] = (230, 230, 230)
                continue

            # Conversion vers Whittaker
            temp_c = adjusted_temp * 60 - 30
            humid_cm = humid * 450

            # Simplification du diagramme de Whittaker
            if temp_c < -5:
                biome = "tundra"
            elif temp_c < 5:
                biome = "taiga"
            elif temp_c < 15:
                biome = "temperate_forest" if humid_cm > 150 else "grassland"
            elif temp_c < 25:
                if humid_cm > 250:
                    biome = "temperate_rainforest"
                elif humid_cm > 100:
                    biome = "savanna"
                else:
                    biome = "desert"
            else:
                biome = "tropical_rainforest" if humid_cm > 200 else "savanna" # pragma: no cover

            biome_colors = {
                "tundra": (170, 170, 200),
                "taiga": (90, 120, 110),
                "temperate_forest": (60, 150, 70),
                "temperate_rainforest": (30, 90, 50),
                "grassland": (190, 180, 90),
                "savanna": (220, 200, 130),
                "desert": (235, 220, 180),
                "tropical_rainforest": (20, 120, 20),
            }

            biome_img[y, x] = biome_colors[biome]

    os.makedirs(DATA_DIR, exist_ok=True)
    Image.fromarray(biome_img).save(output_path)
    print(f"✅ Biome map générée : {output_path}")
