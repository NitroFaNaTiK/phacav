"""
Étape 3 – Calcul de la température zonale à partir des données TRAPPIST-1e
"""

import json
import numpy as np
import matplotlib.pyplot as plt

# Constantes physiques
STEFAN_BOLTZMANN = 5.67e-8  # W·m⁻²·K⁻⁴
SOLAR_RADIUS = 6.96e8       # m
ALBEDO_DEFAULT = 0.306
RESOLUTION = 512
DISTANCE_M_VAL = 0.0293 * 1.496e11  # 0.0293 AU en mètres


def load_planet_data(json_path: str, planet_name: str = "TRAPPIST-1 e") -> dict:
    """Charge les infos d'une planète depuis un fichier JSON."""
    with open(json_path, encoding="utf-8") as file:
        dataset = json.load(file)
    for planet in dataset:
        if planet["pl_name"] == planet_name:
            return planet
    raise ValueError(f"Planète {planet_name} introuvable dans le fichier.")


def compute_star_luminosity(temp_k: float, radius_solar: float) -> float:
    """Renvoie la luminosité d’une étoile à partir de T et rayon."""
    radius_m = radius_solar * SOLAR_RADIUS
    return 4 * np.pi * radius_m**2 * STEFAN_BOLTZMANN * temp_k**4


def compute_global_temperature(
    luminosity_input: float, albedo: float, distance_m: float
) -> float:
    """Renvoie la température globale de la planète en Kelvin."""
    num = luminosity_input * (1 - albedo)
    denom = 16 * np.pi * STEFAN_BOLTZMANN * distance_m**2
    return (num / denom) ** 0.25


def compute_latitudinal_temperature(
    global_temp_input: float, resolution: int = RESOLUTION
) -> tuple[np.ndarray, np.ndarray]:
    """Applique un modèle zonal cos² pour les températures par latitude."""
    lat = np.linspace(-90, 90, resolution)
    temps = global_temp_input * (np.cos(np.radians(lat))) ** 2
    return lat, temps


def plot_latitudinal_temperature(lat: np.ndarray, temps: np.ndarray):
    """Affiche et sauvegarde la courbe des températures."""
    plt.figure(figsize=(10, 4))
    plt.plot(lat, temps, color="orange")
    plt.title("Température par latitude (modèle zonal)")
    plt.xlabel("Latitude (°)")
    plt.ylabel("Température (K)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("data/temp_latitude_curve.png")
    plt.close()
    print("✅ Image générée : data/temp_latitude_curve.png")


if __name__ == "__main__":
    print("📡 Lecture des données de TRAPPIST-1e")
    planet_data = load_planet_data("data/trappist1_planets.json", "TRAPPIST-1 e")

    t_star = planet_data["st_teff"]
    r_star = planet_data["st_rad"]

    print("🔆 Calcul de la luminosité de l’étoile")
    luminosity = compute_star_luminosity(t_star, r_star)

    print("🌍 Calcul de la température globale moyenne")
    global_temp = compute_global_temperature(
        luminosity, ALBEDO_DEFAULT, DISTANCE_M_VAL
    )
    print(f"🌡️  T_moyenne ≈ {global_temp:.2f} K")

    print("🌐 Calcul de la température par latitude (zonal)")
    latitudes, zonal_temps = compute_latitudinal_temperature(global_temp)

    print("🖼️  Génération de la courbe de température")
    plot_latitudinal_temperature(latitudes, zonal_temps)
