"""
data_retriever.py - Récupération et sauvegarde des données d'exoplanètes depuis l'API NASA.
"""

import os
import logging
from io import StringIO
import requests
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


class NASAExoplanetAPI:
    """Classe d'accès à l'API NASA Exoplanet Archive pour récupérer des données exoplanétaires."""

    BASE_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

    def __repr__(self) -> str:
        """Retourne une représentation texte de l'objet NASAExoplanetAPI."""
        return f"<NASAExoplanetAPI base_url={self.BASE_URL}>"

    def _make_request(
        self,
        query: str,
        output_format: str = "json"
    ) -> pd.DataFrame | list[dict[str, any]] | None:
        """Envoie une requête TAP à l'API NASA et retourne les données au format demandé.

        Args:
            query (str): Requête ADQL TAP.
            output_format (str): Format de sortie ("csv" ou "json").

        Returns:
            pd.DataFrame | list[dict] | None: Données retournées ou None en cas d'erreur.
        """
        params = {"query": query, "format": output_format}

        try:
            logger.info("Requête API en cours : %s", query.strip())
            response = requests.get(self.BASE_URL, params=params, timeout=30)
            response.raise_for_status()

            if output_format == "json":
                return response.json()
            if output_format == "csv":
                return pd.read_csv(StringIO(response.text))

            logger.error("Format de retour non supporté : %s", output_format)
            return None

        except requests.exceptions.RequestException as exc:
            logger.error("Erreur lors de la requête API : %s", exc)
            return None

    def get_trappist1_planets_data(self) -> pd.DataFrame | None:
        """Filtre et retourne les données des planètes TRAPPIST-1 e, f, g sous forme de DataFrame.

        Returns:
            pd.DataFrame | None: Données filtrées ou None si erreur ou résultat vide.
        """
        query = (
            "SELECT pl_name, hostname, sy_dist, st_teff, pl_rade, pl_masse, "
            "pl_orbper, pl_eqt, st_rad FROM ps WHERE hostname='TRAPPIST-1' AND default_flag=1"
        )

        data_df = self._make_request(query=query, output_format="csv")
        if data_df is None or data_df.empty:
            logger.error("Aucune donnée récupérée ou DataFrame vide.")
            return None

        target_planets = ['TRAPPIST-1 e', 'TRAPPIST-1 f', 'TRAPPIST-1 g']
        filtered_df = data_df[data_df['pl_name'].isin(target_planets)].copy()

        if not filtered_df.empty:
            logger.info("%d planètes récupérées : %s",
                        len(filtered_df), ", ".join(filtered_df['pl_name']))

            numerical_cols = ['sy_dist', 'st_teff', 'pl_rade', 'pl_masse',
                              'pl_orbper', 'pl_eqt', 'st_rad']
            for col in numerical_cols:
                if col in filtered_df.columns:
                    filtered_df[col] = pd.to_numeric(filtered_df[col], errors='coerce')

            return filtered_df

        logger.warning("Les planètes cibles n'ont pas été trouvées dans les données récupérées.")
        return None


def save_data_to_file(data: pd.DataFrame, filename: str, output_format: str = "json"):
    """Sauvegarde un DataFrame dans un fichier JSON ou CSV, dans le dossier 'data/'.

    Args:
        data (pd.DataFrame): Données à sauvegarder.
        filename (str): Nom du fichier de sortie.
        output_format (str): 'json' ou 'csv'.
    """
    if data is None or data.empty:
        logger.warning("Aucune donnée à sauvegarder.")
        return

    output_dir = "data"
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)

    try:
        if output_format == "json":
            data.to_json(filepath, orient="records", indent=4)
        elif output_format == "csv":
            data.to_csv(filepath, index=False)
        else:
            logger.error("Format de sauvegarde non supporté : %s", output_format)
            return

        logger.info("Données sauvegardées dans '%s' (format: %s)", filepath, output_format)

    except (OSError, IOError) as exc:
        logger.error("Erreur lors de la sauvegarde du fichier '%s' : %s", filepath, exc)


if __name__ == "__main__":
    logger.info("Début de l'étape 1 : récupération des données TRAPPIST-1")
    api_client = NASAExoplanetAPI()
    df = api_client.get_trappist1_planets_data()

    if df is not None:
        save_data_to_file(df, "trappist1_planets.json", "json")
        save_data_to_file(df, "trappist1_planets.csv", "csv")
    else:
        logger.error("Impossible de continuer, données non récupérées.")

    logger.info("Fin de l'étape 1.")
