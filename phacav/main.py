# file: phacav/main.py

import os
import numpy as np
from phacav.terrain_generator import generate_altitude_map, save_altitude_image, save_altitude_matrix
from phacav.temperature_generator import generate_temperature_map, save_temperature_image, show_temperature_map
from phacav.atmosphere_generator import generate_wind_field, save_wind_field_quiver, show_wind_field_quiver
from phacav.hydrosphere_generator import generate_water_mask, save_water_mask_image
from phacav.humidity_generator import generate_humidity_map, save_humidity_image, show_humidity_map
from phacav.biome_generator import generate_biome_map, save_biome_map_image, show_biome_map

def main():
    os.makedirs("data", exist_ok=True)

    # 1. Terrain
    altitude = generate_altitude_map()
    save_altitude_image(altitude)
    save_altitude_matrix(altitude)

    # 2. Température
    temperature = generate_temperature_map()
    save_temperature_image(temperature)
    show_temperature_map(temperature)
    np.save("data/temperature_map.npy", temperature)

    # 3. Atmosphère (vents)
    wind = generate_wind_field()
    np.save("data/wind_map.npy", wind)
    save_wind_field_quiver(wind)
    show_wind_field_quiver(wind)

    # 4. Hydrosphère (eau)
    water_mask = generate_water_mask(altitude)
    save_water_mask_image(water_mask)

    # 5. Humidité
    humidity = generate_humidity_map(altitude, temperature, wind)
    save_humidity_image(humidity)
    show_humidity_map(humidity)
    np.save("data/humidity_map.npy", humidity)

    # 6. Biomes
    biome_map = generate_biome_map(temperature, humidity)
    save_biome_map_image(biome_map)
    show_biome_map(biome_map)
    np.save("data/biome_map.npy", biome_map)

    print("🌍 Tous les fichiers de simulation générés avec succès dans le dossier 'data/'.")

if __name__ == "__main__":
    wind = generate_wind_field()
    save_wind_field_quiver(wind)
    np.save("data/wind_field.npy", wind)  # ← essentielle pour humidity_generator
    print("Champ de vent sauvegardé dans 'data/wind_field.npy' et 'data/wind_vector_field.png'")
