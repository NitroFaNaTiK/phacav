"""
main.py – Orchestrateur des étapes impaires du pipeline PHACAV

Étapes :
1) Récupération des données exoplanétaires
2) Génération des cartes d'altitude et de nuages
3) Calcul thermique et génération de la texture
5) Simulation atmosphérique (vents)
7) Rendu 3D final
"""

import os
import sys
import logging
import numpy as np

from phacav.data_retriever import NASAExoplanetAPI, save_data_to_file
from phacav.generator import generate_altitude_map, generate_cloud_map
from phacav.hydro import compute_hydrosphere_map
from phacav.utils import load_planet_data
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
from phacav.humidity import generate_humidity_map
from phacav.biome import generate_biome_map
from phacav.atmosphere import simulate_convection_field, export_quiver_map
from phacav.render import apply_texture_with_relief

# Configuration du logger
logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

DATA_DIR = "data"


def step1_retrieve():
    """Étape 1 : récupération des données exoplanétaires depuis l’API NASA."""
    logger.info("Début de l'étape 1 : récupération des données TRAPPIST-1")
    api_client = NASAExoplanetAPI()
    df = api_client.get_trappist1_planets_data()
    if df is not None:
        os.makedirs(DATA_DIR, exist_ok=True)
        save_data_to_file(df, "trappist1_planets.json", "json")
        save_data_to_file(df, "trappist1_planets.csv", "csv")
        logger.info("Fin de l'étape 1")
    else:
        logger.error("Impossible de continuer, données non récupérées.")
        sys.exit(1)


def step2_generate_maps():
    """Étape 2 : génération des cartes d'altitude et de nuages."""
    logger.info("Étape 2 : génération des cartes d'altitude et de nuages")
    os.makedirs(DATA_DIR, exist_ok=True)
    alt = generate_altitude_map()
    alt.save(f"{DATA_DIR}/altitude_map.png")
    logger.info("Altitude map saved to %s/altitude_map.png", DATA_DIR)
    clouds = generate_cloud_map()
    clouds.save(f"{DATA_DIR}/cloud_map.png")
    logger.info("Cloud map saved to %s/cloud_map.png", DATA_DIR)


def step3_climate():
    """Étape 3 : calcul thermique et génération de la texture thermique."""
    logger.info("Étape 3 : calcul thermique et génération de la texture")
    planet = load_planet_data(f"{DATA_DIR}/trappist1_planets.json")
    logger.info("Calcul de la luminosité de l’étoile")
    luminosity = compute_star_luminosity(planet["st_teff"], planet["st_rad"])
    logger.info("Calcul de la température globale")
    global_temp = compute_global_temperature(luminosity, ALBEDO_DEFAULT, DISTANCE_M)
    logger.info("Température globale calculée : %s K", global_temp)
    profile = compute_zonal_profile(global_temp)
    latitudes = np.linspace(-90, 90, RESOLUTION)
    logger.info("Génération de la courbe température vs latitude")
    plot_latitudinal_temperature(latitudes, profile)
    logger.info("Génération de la texture thermique plate")
    generate_thermal_texture(profile)

def step4_hydrosphere():
    """Étape 4 : Hydrosphère – détection des mers selon le niveau 0."""
    logger.info("Étape 4 : Hydrosphère (zones d'eau)")
    compute_hydrosphere_map()

def step5_atmosphere():
    logger.info("Étape 5 : simulation atmosphérique (vents)")
    u, v, _ = simulate_convection_field()  # ⬅️ ignore la vitesse ici
    export_quiver_map(u, v, step=32, output=f"{DATA_DIR}/wind_quiver_map.png")

def step6_0_generate_humidity():
    """Étape 6_0 : génération de la carte d'humidité à partir de l'altitude."""
    logger.info("Étape 6_0 : génération de la carte d'humidité")
    generate_humidity_map()

def step6_generate_biomes():
    generate_biome_map()

def step7_render():
    """Étape 7 : rendu 3D final – affichage de la planète texturée."""
    logger.info("Étape 7 : rendu 3D final")
    apply_texture_with_relief(
        temp_path=f"{DATA_DIR}/temp_texture.png",
        altitude_path=f"{DATA_DIR}/altitude_map.png",
        cloud_path=f"{DATA_DIR}/cloud_map.png",
    )


def main():
    """Point d’entrée principal : exécute les étapes impaires dans l’ordre."""
    step1_retrieve()
    step2_generate_maps()
    step3_climate()
    step4_hydrosphere()
    step5_atmosphere()
    step6_0_generate_humidity()
    step6_generate_biomes()
    step7_render()


if __name__ == "__main__":
    main()
