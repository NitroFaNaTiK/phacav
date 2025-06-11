# file: phacav/humidity_generator.py

import numpy as np
import matplotlib.pyplot as plt
import os

def generate_humidity_map(altitude: np.ndarray, temperature: np.ndarray, wind: np.ndarray) -> np.ndarray:
    norm_alt = 1.0 - (altitude - altitude.min()) / np.ptp(altitude)

    temperature_c = temperature - 273.15
    norm_temp = (temperature_c - temperature_c.min()) / np.ptp(temperature_c)

    wind_magnitude = np.linalg.norm(wind[:, :, :2], axis=2)
    norm_wind = (wind_magnitude - wind_magnitude.min()) / np.ptp(wind_magnitude)

    humidity = 0.6 * norm_alt + 0.3 * norm_temp + 0.1 * norm_wind
    humidity = np.clip(humidity, 0, 1)

    return humidity

def show_humidity_map(humidity: np.ndarray):
    plt.imshow(humidity, cmap="Blues")
    plt.colorbar(label="Humidité (0–1)")
    plt.title("Carte d'humidité")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.show()

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    altitude = np.load("data/altitude_map.npy")
    temperature = np.load("data/temperature_map.npy")
    wind = np.load("data/wind_field.npy")

    humidity = generate_humidity_map(altitude, temperature, wind)
    np.save("data/humidity_map.npy", humidity)
    plt.imsave("data/humidity_map.png", humidity, cmap="Blues")

    show_humidity_map(humidity)
    print("✔️ Humidity map saved and displayed.")
