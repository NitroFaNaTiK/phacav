# phacav/main.py

"""
main.py – Orchestrateur du pipeline PHACAV

Étapes :
1) Récupération des données exoplanétaires
2) Génération des cartes (altitude, humidité, nuages)
3) Simulation thermique
4) Hydrosphère (zones marines)
5) Simulation atmosphérique (vents)
6) Génération des biomes
7) Rendu 3D final
"""

import os
import sys
import logging
import numpy as np

from phacav.data_retriever import NASAExoplanetAPI, save_data_to_file
from phacav.generator import generate_altitude_map, generate_cloud_map
from phacav.humidity import generate_humidity_map
from phacav.hydro import compute_hydrosphere_map
from phacav.climate import (
    compute_star_luminosity,
    compute_global_temperature,
    compute_zonal_profile,
    plot_latitudinal_temperature,
    generate_thermal_texture,
    ALBEDO_DEFAULT,
    DISTANCE_M,
    RESOLUTION,
)
from phacav.biome import generate_biome_map
from phacav.atmosphere import simulate_convection_field, export_quiver_map
from phacav.render import apply_texture_with_button
from phacav.utils import load_planet_data
from phacav.visual2d import display_interactive_map


# Logger
logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

DATA_DIR = "data"


def step1_retrieve():
    logger.info("Étape 1 : récupération des données exoplanétaires")
    api = NASAExoplanetAPI()
    df = api.get_trappist1_planets_data()
    if df is not None:
        os.makedirs(DATA_DIR, exist_ok=True)
        save_data_to_file(df, "trappist1_planets.json", "json")
        save_data_to_file(df, "trappist1_planets.csv", "csv")
        logger.info("✅ Données récupérées et enregistrées")
    else:
        logger.error("❌ Impossible de récupérer les données exoplanétaires")
        sys.exit(1)


def step2_generate_maps():
    logger.info("Étape 2 : génération des cartes d'altitude, humidité, nuages")
    alt = generate_altitude_map()
    alt.save(f"{DATA_DIR}/altitude_map.png")
    logger.info("✅ Altitude map générée")

    generate_humidity_map()
    logger.info("✅ Humidity map générée")

    cloud = generate_cloud_map()
    cloud.save(f"{DATA_DIR}/cloud_map.png")
    logger.info("✅ Cloud map générée")


def step3_climate():
    logger.info("Étape 3 : calcul thermique et texture")
    planet = load_planet_data(f"{DATA_DIR}/trappist1_planets.json")
    luminosity = compute_star_luminosity(planet["st_teff"], planet["st_rad"])
    global_temp = compute_global_temperature(luminosity, ALBEDO_DEFAULT, DISTANCE_M)
    logger.info("🌡 Température globale : %.2f K", global_temp)

    profile = compute_zonal_profile(global_temp)
    lat = np.linspace(-90, 90, RESOLUTION)
    plot_latitudinal_temperature(lat, profile)
    generate_thermal_texture(profile)
    logger.info("✅ Texture thermique générée")


def step4_hydrosphere():
    logger.info("Étape 4 : détection des mers")
    compute_hydrosphere_map()
    logger.info("✅ Hydrosphère calculée")


def step5_atmosphere():
    logger.info("Étape 5 : simulation atmosphérique (vents)")
    u, v, _ = simulate_convection_field()
    export_quiver_map(u, v, step=32, output=f"{DATA_DIR}/wind_quiver_map.png")
    logger.info("✅ Carte vectorielle des vents générée")


def step6_generate_biomes():
    logger.info("Étape 6 : génération des biomes")
    generate_biome_map()
    logger.info("✅ Biome map générée")

def step7_0_visual2d():
    logger.info("Étape 7 : visualisation 2D interactive")
    try:
        display_interactive_map(f"{DATA_DIR}/biome_map.png")
    except FileNotFoundError as exc:
        logger.warning("❗ Visualisation 2D non affichée : %s", exc)


def step7_render():
    logger.info("Étape 7 : rendu 3D final")
    apply_texture_with_button(
        altitude_path=f"{DATA_DIR}/altitude_map.png",
        biome_path=f"{DATA_DIR}/biome_map.png",
        cloud_path=f"{DATA_DIR}/cloud_map.png"
    )

def main(): # pragma: no cover
    step1_retrieve()
    step2_generate_maps()
    step3_climate()
    step4_hydrosphere()
    step5_atmosphere()
    step6_generate_biomes()
    choice = input("🔍 Voulez-vous afficher la carte en 2D ou 3D ? (2d/enter) : ").strip().lower()
    if choice == "2d":
        step7_0_visual2d()

    step7_render()

if __name__ == "__main__": # pragma: no cover
    main()
