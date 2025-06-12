# file: phacav/humidity_generator.py

import numpy as np
import matplotlib.pyplot as plt
import os


def safe_normalize(arr):
    ptp = np.ptp(arr)
    if ptp == 0:
        return np.zeros_like(arr)
    return (arr - np.min(arr)) / ptp


def generate_humidity_map(altitude: np.ndarray, temperature: np.ndarray, wind: np.ndarray) -> np.ndarray:
    norm_alt = 1.0 - safe_normalize(altitude)

    temperature_c = temperature - 273.15
    norm_temp = safe_normalize(temperature_c)

    wind_magnitude = np.linalg.norm(wind[:, :, :2], axis=2)
    norm_wind = safe_normalize(wind_magnitude)

    humidity = 0.6 * norm_alt + 0.3 * norm_temp + 0.1 * norm_wind
    return np.clip(humidity, 0, 1)


def show_humidity_map(humidity: np.ndarray):
    plt.figure(figsize=(10, 5))
    plt.imshow(humidity, cmap='YlGnBu')
    plt.colorbar(label="Taux d'humidité (0–1)")
    plt.title("Carte d'humidité")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    altitude = np.load("data/altitude_map.npy")
    temperature = np.load("data/temperature_map.npy")
    wind = np.load("data/wind_field.npy")

    humidity = generate_humidity_map(altitude, temperature, wind)
    np.save("data/humidity_map.npy", humidity)
    plt.imsave("data/humidity_map.png", humidity, cmap="YlGnBu")
    show_humidity_map(humidity)
    print("✔️ Humidity map saved and displayed.")
