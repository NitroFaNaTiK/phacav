# src/data_retriever.py
"""
Module pour la récupération des données d'exoplanètes depuis l'API NASA Exoplanet Archive.
Gère l'interrogation de l'API et la sauvegarde des données résultantes.
"""

import os
import json
from io import StringIO

import requests
import pandas as pd

class NASAExoplanetAPI:
    """
    Classe pour interagir avec l'API NASA Exoplanet Archive.
    Gère la récupération des données des planètes et de leurs étoiles hôtes.
    """
    BASE_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

    def _make_request(self, query: str, output_format: str = "json") -> pd.DataFrame | list | None:
        """
        Effectue une requête à l'API de la NASA Exoplanet Archive.
        :param query: La requête TAP (Table Access Protocol).
        :param output_format: Le format de retour ('json' ou 'csv').
        :return: DataFrame pandas pour CSV, liste de dict pour JSON, ou None en cas d'erreur.
        """
        params = {
            "query": query,
            "format": output_format
        }
        
        try:
            print(f"DEBUG: Requête API : {query.strip()}")
            response = requests.get(self.BASE_URL, params=params, timeout=30)
            response.raise_for_status() # Lève une exception pour les codes d'état d'erreur HTTP (4xx ou 5xx)

            if output_format == "json":
                return response.json()
            if output_format == "csv": # Correction: Supprimé "el" de "elif" pour R1705
                # Lire les données CSV directement dans un DataFrame pandas
                return pd.read_csv(StringIO(response.text))
            
            print(f"Erreur: Format de retour non supporté: {output_format}")
            return None

        except requests.exceptions.RequestException as e:
            print(f"Erreur lors de la requête API: {e}")
            return None
        # Le bloc 'except Exception' générique est supprimé ici car requests.exceptions.RequestException est déjà géré.
        # Si d'autres types d'erreurs étaient attendus, ils devraient être attrapés spécifiquement.

    def get_trappist1_planets_data(self) -> pd.DataFrame | None:
        """
        Récupère les données des planètes du système TRAPPIST-1 (e, f, g) et de leur étoile.
        Utilise la table 'ps' (Planetary Systems) et des noms de colonnes vérifiés.
        """
        
        # Requête ADQL sur une seule ligne, comme recommandé par les "Best Practices" de l'API.
        # Inclut toutes les colonnes utiles demandées par le projet : nom, hostname, distance, température étoile, rayon, masse, période, température équilibre.
        # Le filtre 'default_flag=1' est inclus pour obtenir les solutions par défaut.
        query = "SELECT pl_name, hostname, sy_dist, st_teff, pl_rade, pl_masse, pl_orbper, pl_eqt FROM ps WHERE hostname='TRAPPIST-1' AND default_flag=1"
        
        data_df = self._make_request(query=query, output_format="csv") # Correction: Renommé 'format' en 'output_format'
        
        if data_df is None or data_df.empty:
            print("\nÉchec: Aucune donnée n'a été récupérée pour le système TRAPPIST-1 ou le DataFrame est vide.")
            return None # Correction: Supprimé "else" pour R1705

        print("\n--- DEBUG: Données brutes de TRAPPIST-1 avec la requête corrigée ---")
        print(data_df.to_string()) # Affiche tout le DataFrame pour inspection
        
        # Filtrer spécifiquement pour les planètes TRAPPIST-1 e, f, g, comme demandé par le projet.
        target_planets_names = ['TRAPPIST-1 e', 'TRAPPIST-1 f', 'TRAPPIST-1 g']
        # Utilisation de .copy() pour éviter SettingWithCopyWarning et travailler sur une copie sûre du DataFrame
        filtered_df = data_df[data_df['pl_name'].isin(target_planets_names)].copy() 
        
        if not filtered_df.empty:
            print(f"\nSuccès: {len(filtered_df)} planètes du système TRAPPIST-1 (e, f, g) récupérées.")
            
            # Conversion des colonnes numériques au bon type, gérant les valeurs manquantes ou non-numériques.
            numerical_cols = ['sy_dist', 'st_teff', 'pl_rade', 'pl_masse', 'pl_orbper', 'pl_eqt']
            for col in numerical_cols:
                if col in filtered_df.columns:
                    filtered_df[col] = pd.to_numeric(filtered_df[col], errors='coerce') 
            
            return filtered_df
        
        print("\nAvertissement: Les planètes TRAPPIST-1 e, f, g n'ont pas été trouvées dans les données filtrées.")
        print("Planètes trouvées pour TRAPPIST-1 dans les données brutes (si d'autres planètes ou paramètres existent) :")
        if 'pl_name' in data_df.columns:
            print(data_df['pl_name'].unique())
        return None # Correction: Supprimé "else" pour R1705


def save_data_to_file(data: pd.DataFrame, filename: str, output_format: str = "json"): # Correction: Renommé 'format' en 'output_format'
    """
    Sauvegarde un DataFrame pandas dans un fichier JSON ou CSV.
    Crée le répertoire 'data/' s'il n'existe pas.
    :param data: Le DataFrame à sauvegarder.
    :param filename: Le nom du fichier de sortie.
    :param output_format: Le format de sortie ('json' ou 'csv').
    """
    if data is None or data.empty:
        print("Aucune donnée à sauvegarder car le DataFrame est vide ou None.")
        return

    output_dir = "data"
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
            print(f"Répertoire '{output_dir}/' créé.")
        except OSError as e: # Plus spécifique que Exception
            print(f"Erreur lors de la création du répertoire '{output_dir}/': {e}")
            return
    
    filepath = os.path.join(output_dir, filename)

    try:
        if output_format == "json": # Correction: Renommé 'format' en 'output_format'
            data.to_json(filepath, orient="records", indent=4)
        elif output_format == "csv": # Correction: Renommé 'format' en 'output_format'
            data.to_csv(filepath, index=False)
        else:
            print(f"Erreur: Format de sauvegarde non supporté: {output_format}") # Correction: Renommé 'format' en 'output_format'
            return
        
        print(f"Données sauvegardées avec succès dans '{filepath}' (format: {output_format}).") # Correction: Renommé 'format' en 'output_format'
    except IOError as e: # Plus spécifique que Exception pour les erreurs de fichier
        print(f"Erreur d'E/S lors de la sauvegarde du fichier '{filepath}': {e}")
    except Exception as e: # Capture d'autres erreurs inattendues, mais plus rare
        print(f"Erreur inattendue lors de la sauvegarde du fichier '{filepath}': {e}")


if __name__ == "__main__":
    print("Début de l'Étape 1: Récupération des données exoplanétaires")
    api_client = NASAExoplanetAPI()
    
    trappist1_planets_df = api_client.get_trappist1_planets_data()
    
    if trappist1_planets_df is not None:
        print("\n--- Aperçu des données TRAPPIST-1 récupérées (premières lignes) ---")
        print(trappist1_planets_df.head().to_string())

        print("\n--- Sauvegarde des données ---")
        save_data_to_file(trappist1_planets_df, "trappist1_planets.json", output_format="json") # Correction: Renommé 'format' en 'output_format'
        save_data_to_file(trappist1_planets_df, "trappist1_planets.csv", output_format="csv") # Correction: Renommé 'format' en 'output_format'
    else:
        print("\nÉtape 1 terminée avec des problèmes : Impossible de récupérer les données des planètes TRAPPIST-1.")

    print("\nFin de l'Étape 1.")