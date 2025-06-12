# file: phacav/humidity_generator.py

"""
Module de génération de la carte d'humidité à partir de l'altitude,
la température et le champ de vent.
"""

import os
import numpy as np
import matplotlib.pyplot as plt


def safe_normalize(arr: np.ndarray) -> np.ndarray:
    """
    Normalise un tableau entre 0 et 1 en évitant les divisions par zéro.

    Args:
        arr (np.ndarray): Tableau à normaliser

    Returns:
        np.ndarray: Tableau normalisé
    """
    ptp = np.ptp(arr)
    if ptp == 0:
        return np.zeros_like(arr)
    return (arr - np.min(arr)) / ptp


def generate_humidity_map(
    altitude: np.ndarray, temperature: np.ndarray, wind: np.ndarray
) -> np.ndarray:
    """
    Génère une carte d'humidité en fonction de l'altitude, la température et le vent.

    Args:
        altitude (np.ndarray): Carte d'altitude
        temperature (np.ndarray): Carte de température en Kelvin
        wind (np.ndarray): Champ de vent 3D

    Returns:
        np.ndarray: Carte d'humidité normalisée entre 0 et 1
    """
    norm_alt = 1.0 - safe_normalize(altitude)

    temperature_c = temperature - 273.15
    norm_temp = safe_normalize(temperature_c)

    wind_magnitude = np.linalg.norm(wind[:, :, :2], axis=2)
    norm_wind = safe_normalize(wind_magnitude)

    humidity = 0.6 * norm_alt + 0.3 * norm_temp + 0.1 * norm_wind
    return np.clip(humidity, 0, 1)


def show_humidity_map(humidity: np.ndarray) -> None:
    """
    Affiche la carte d'humidité avec une échelle colorée.

    Args:
        humidity (np.ndarray): Carte d'humidité
    """
    plt.figure(figsize=(10, 5))
    plt.imshow(humidity, cmap="YlGnBu")
    plt.colorbar(label="Taux d'humidité (0–1)")
    plt.title("Carte d'humidité")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    ALT_PATH = "data/altitude_map.npy"
    TEMP_PATH = "data/temperature_map.npy"
    WIND_PATH = "data/wind_field.npy"
    HUMIDITY_PATH = "data/humidity_map.npy"
    HUMIDITY_IMG = "data/humidity_map.png"

    altitude = np.load(ALT_PATH)
    temperature = np.load(TEMP_PATH)
    wind = np.load(WIND_PATH)

    humidity = generate_humidity_map(altitude, temperature, wind)
    np.save(HUMIDITY_PATH, humidity)
    plt.imsave(HUMIDITY_IMG, humidity, cmap="YlGnBu")
    show_humidity_map(humidity)

    print("✔️ Humidity map saved and displayed.")
