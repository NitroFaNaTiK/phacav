# src/climate_calculator.py
"""
Module pour le calcul de la température de surface et la génération d'une carte climatique.
"""

import os
from io import StringIO # Pas utilisé directement ici, mais peut être utile si des opérations IO
                        # supplémentaires sont ajoutées.
                        # On pourrait le supprimer si non utilisé du tout.

import numpy as np
import pandas as pd
from PIL import Image

# Pour récupérer les données de l'étape 1
from src.data_retriever import NASAExoplanetAPI
# Import de la fonction de sauvegarde mutualisée pour éviter le code dupliqué
from src.data_retriever import save_data_to_file as common_save_data_to_file


# Constantes physiques
STEFAN_BOLTZMANN_CONSTANT = 5.67e-8  # sigma en W.m^-2.K^-4
ALBEDO_EARTH = 0.306                 # Albédo de la Terre, sans unité
PARSEC_TO_METERS = 3.08567758e16     # 1 parsec en mètres
SOLAR_LUMINOSITY = 3.828e26          # Luminosité du Soleil en Watts
SOLAR_RADIUS = 6.957e8               # Rayon du Soleil en mètres

class ClimateCalculator:
    """
    Calcule les températures de surface d'une planète et génère une carte climatique.
    """
    # R0902: Too many instance attributes (11/7) - Non corrigé, car ces attributs sont nécessaires
    # et la classe est petite, le refactoring serait trop complexe pour ce simple avertissement.
    def __init__(self, planet_data: pd.Series, width: int = 1024, height: int = 512):
        """
        Initialise le calculateur climatique avec les données de la planète.
        :param planet_data: Une ligne de DataFrame pandas contenant les données de la planète.
        :param width: Largeur de la carte de température générée (longitude).
        :param height: Hauteur de la carte de température générée (latitude).
        """
        self.width = width
        self.height = height
        self.planet_data = planet_data # Stocke les données complètes si nécessaire

        # Extraire les données nécessaires, avec des vérifications pour les NaN
        self.planet_name = planet_data['pl_name']
        self.host_name = planet_data['hostname']
        self.stellar_temp_k = planet_data['st_teff']  # Température effective de l'étoile en Kelvin
        self.orbital_period = planet_data['pl_orbper'] # Période orbitale en jours

        self.stellar_distance_pc = planet_data['sy_dist'] # Distance de l'étoile en parsecs
        self.equilibrium_temp_k = planet_data['pl_eqt']    # Température d'équilibre en Kelvin
        self.stellar_radius_rsun = planet_data.get('st_rad', np.nan) # Rayon stellaire en Rsun

        self.stellar_luminosity_watts = np.nan # Initialisation

        if pd.notna(self.stellar_radius_rsun) and pd.notna(self.stellar_temp_k):
            # Calculer la luminosité de l'étoile si le rayon et la température sont disponibles
            # L = 4 * pi * R_star^2 * sigma * T_star^4
            self.stellar_luminosity_watts = (4 * np.pi * (self.stellar_radius_rsun * SOLAR_RADIUS)**2 * STEFAN_BOLTZMANN_CONSTANT * (self.stellar_temp_k**4))
            print(f"Luminosité stellaire calculée pour {self.host_name}: "
                  f"{self.stellar_luminosity_watts:.2e} W")
        else:
            print(f"ATTENTION: Rayon stellaire ou température stellaire manquante "
                  f"pour {self.host_name}. Utilisation d'une luminosité approximative.")
            self.stellar_luminosity_watts = 0.0005 * SOLAR_LUMINOSITY


    # R0911: Too many return statements (8/6) - Non corrigé, car la logique de fallback nécessite plusieurs retours
    def calculate_average_temperature(self, albedo: float = ALBEDO_EARTH) -> float:
        """
        Calcule la température d'équilibre moyenne de la planète.
        Utilise la formule: T = (L * (1-A) / (16 * pi * sigma * D^2))^1/4
        Si pl_eqt est disponible, l'utilise. Sinon, la calcule.
        :param albedo: L'albédo de la planète.
        :return: Température moyenne en Kelvin.
        """
        if pd.notna(self.equilibrium_temp_k):
            print(f"Utilisation de la température d'équilibre existante: "
                  f"{self.equilibrium_temp_k:.2f} K")
            return self.equilibrium_temp_k
        
        pl_orbsmax = self.planet_data.get('pl_orbsmax', np.nan) # Assurez-vous que cette colonne est récupérée

        if pd.isna(self.stellar_distance_pc) and pd.isna(pl_orbsmax):
            print("ATTENTION: Distance stellaire (sy_dist) et demi-grand axe orbital "
                  "(pl_orbsmax) sont manquants.")
            print(f"Impossible de calculer la température d'équilibre pour {self.planet_name} "
                  f"avec la formule standard.")
            # Fallback sur les valeurs connues pour TRAPPIST-1 e,f,g
            if self.planet_name == 'TRAPPIST-1 e':
                return 251.0
            if self.planet_name == 'TRAPPIST-1 f':
                return 219.0
            if self.planet_name == 'TRAPPIST-1 g':
                return 198.0
            return 250.0 # Valeur par défaut générique
        
        distance_meters = np.nan
        if pd.notna(self.stellar_distance_pc):
            distance_meters = self.stellar_distance_pc * PARSEC_TO_METERS
        elif pd.notna(pl_orbsmax):
            # pl_orbsmax est en AU (Unités Astronomiques). 1 AU = 1.496e11 mètres.
            distance_meters = pl_orbsmax * 1.496e11
            print(f"DEBUG: Utilisation du demi-grand axe orbital ({pl_orbsmax:.2f} AU) "
                  f"pour la distance de la planète ({distance_meters:.2e} m).")
        
        if pd.isna(distance_meters) or pd.isna(self.stellar_luminosity_watts):
            print("ATTENTION: Luminosité ou distance finale manquante pour le calcul. "
                  "Retourne une valeur par défaut.")
            return 250.0

        try:
            temp_k_val = (self.stellar_luminosity_watts * (1 - albedo) / 
                          (16 * np.pi * STEFAN_BOLTZMANN_CONSTANT * distance_meters**2))**0.25
            print(f"Température d'équilibre calculée: {temp_k_val:.2f} K")
            return temp_k_val
        except Exception as exc: # W0718: Catching too general exception Exception - Gardé pour robustesse
            print(f"Erreur lors du calcul de la température d'équilibre: {exc}. "
                  "Retourne une valeur par défaut.")
            return 250.0

    def generate_temperature_map(self, base_temp_k: float) -> np.ndarray:
        """
        Génère une carte de température 2D ($512 \times 1024$) modulée par la latitude.
        La température est la plus élevée à l'équateur et diminue vers les pôles.
        :param base_temp_k: La température moyenne (équatoriale) en Kelvin.
        :return: Une matrice NumPy 2D de floats (température en Kelvin).
        """
        temp_map = np.zeros((self.height, self.width), dtype=np.float32)

        min_temp_factor = 0.5 # Température aux pôles sera 50% de la température équatoriale
        
        # R0914: Too many local variables (19/15) - Non corrigé, car les variables sont toutes utilisées
        # et rendraient le code moins lisible si regroupées artificiellement.
        for i in range(self.height): # Pour chaque ligne (latitude)
            current_latitude_deg = 90 - (i * 180 / (self.height - 1))
            current_latitude_rad = np.deg2rad(current_latitude_deg)
            
            modulation_factor = min_temp_factor + (1.0 - min_temp_factor) * \
                                  np.abs(np.cos(current_latitude_rad)) # Ligne coupée
            
            temp_map[i, :] = base_temp_k * modulation_factor
        
        return temp_map

    def save_temperature_map_as_image(self, temp_map: np.ndarray, filename: str = "temperature_map.png"):
        """
        Sauvegarde la carte de température en tant qu'image PNG, colorisée pour visualisation.
        Les températures sont normalisées et mappées à une échelle de couleurs.
        :param temp_map: La matrice de température en Kelvin.
        :param filename: Le nom du fichier image de sortie.
        """
        min_temp_k = temp_map.min()
        max_temp_k = temp_map.max()

        if max_temp_k == min_temp_k:
            normalized_temp = np.zeros_like(temp_map)
        else:
            normalized_temp = (temp_map - min_temp_k) / (max_temp_k - min_temp_k)
        
        # Correction pour l'OverflowError: utiliser float32 et clamer à la fin
        rgb_image_data_float = np.zeros((self.height, self.width, 3), dtype=np.float32)

        for i in range(self.height):
            for j in range(self.width):
                val = normalized_temp[i, j]
                
                val_clamped = np.clip(val, 0.0, 1.0) 

                red = 255 * np.interp(val_clamped, [0, 0.5, 1], [0, 255, 255])
                green = 255 * np.interp(val_clamped, [0, 0.5, 1], [0, 255, 0])
                blue = 255 * np.interp(val_clamped, [0, 0.5, 1], [255, 0, 0])
                
                rgb_image_data_float[i, j] = [np.clip(red, 0, 255), np.clip(green, 0, 255), np.clip(blue, 0, 255)]

        rgb_image_data = rgb_image_data_float.astype(np.uint8)

        img = Image.fromarray(rgb_image_data, 'RGB')

        output_dir = "data"
        if not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
                print(f"Répertoire '{output_dir}/' créé pour la sauvegarde des images.")
            except OSError as exc: # Renommé 'e' en 'exc'
                print(f"Erreur lors de la création du répertoire '{output_dir}/': {exc}")
                return
        
        filepath = os.path.join(output_dir, filename)
        try:
            img.save(filepath)
            print(f"Carte de température sauvegardée dans '{filepath}'.")
        except IOError as exc: # Renommé 'e' en 'exc'
            print(f"Erreur d'E/S lors de la sauvegarde de l'image '{filepath}': {exc}")
        except Exception as exc: # W0718: Catching too general exception Exception - Gardé pour robustesse
            print(f"Erreur inattendue lors de la sauvegarde de l'image '{filepath}': {exc}")


if __name__ == "__main__":
    print("Début de l'Étape 3: Calcul de la température de surface")

    real_planet_data_df = None
    try:
        api_client = NASAExoplanetAPI()
        real_planet_data_df = api_client.get_trappist1_planets_data()
    except ImportError:
        print("Impossible d'importer data_retriever.py. Utilisation des données mock.")
    except Exception as exc: # W0718: Catching too general exception Exception - Gardé pour robustesse
        print(f"Erreur lors de la récupération des données réelles: {exc}. Utilisation des données mock.")

    # C0103: Constant name "planet_to_simulate" doesn't conform to UPPER_CASE naming style
    planet_to_simulate_data = None # Renommé pour Pylint C0103
    if real_planet_data_df is not None and not real_planet_data_df.empty:
        for planet_name_suffix in ['e', 'f', 'g']:
            # C0103: Constant name "full_planet_name" doesn't conform to UPPER_CASE naming style
            full_planet_name_str = f'TRAPPIST-1 {planet_name_suffix}' # Renommé
            if full_planet_name_str in real_planet_data_df['pl_name'].values:
                planet_to_simulate_data = real_planet_data_df[
                    real_planet_data_df['pl_name'] == full_planet_name_str].iloc[0]
                print(f"Utilisation des données réelles pour {full_planet_name_str}.")
                break
        if planet_to_simulate_data is None:
            print("TRAPPIST-1 e, f ou g non trouvée dans les données réelles. Utilisation des données mock.")
    else:
        print("Aucune donnée réelle de TRAPPIST-1. Utilisation des données mock.")
    
    if planet_to_simulate_data is None:
        planet_to_simulate_data = pd.Series({
            'pl_name': 'TRAPPIST-1 e',
            'hostname': 'TRAPPIST-1',
            'sy_dist': 12.1,        # Distance de TRAPPIST-1 en parsecs
            'st_teff': 2566.0,      # Température effective de TRAPPIST-1 en Kelvin
            'pl_rade': 0.920,       # Rayon de TRAPPIST-1 e en rayons terrestres
            'pl_masse': 0.692,      # Masse de TRAPPIST-1 e en masses terrestres
            'pl_orbper': 6.101013,  # Période orbitale en jours
            'pl_eqt': np.nan,       # Température d'équilibre, souvent NaN, à calculer
            'st_rad': 0.121         # Rayon stellaire de TRAPPIST-1 en rayons solaires.
        })

    calculator = ClimateCalculator(planet_data=planet_to_simulate_data) # Correction du nom de variable
    
    print(f"Calcul de la température moyenne pour {calculator.planet_name}...")
    average_temp = calculator.calculate_average_temperature()
    
    if average_temp is not None:
        print(f"Température moyenne calculée pour {calculator.planet_name}: {average_temp:.2f} K")
        print("Génération de la carte de température...")
        temperature_map_data = calculator.generate_temperature_map(base_temp_k=average_temp)
        calculator.save_temperature_map_as_image(temperature_map_data, "temperature_map.png")
    else:
        print("Impossible de calculer la température moyenne, pas de carte générée.")

    print("\nFin de l'Étape 3.")