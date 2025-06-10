# file: test/test_export_data.py

import os
import sys
import pandas as pd

# Ajout du chemin du dossier parent au PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Api.fetch_exoplanet_data import save_data

def test_save_data_creates_files(tmp_path):
    test_df = pd.DataFrame([
        {"pl_name": "Test-1", "hostname": "TestStar", "st_teff": 3000, "st_rad": 0.1, "st_mass": 0.08, "sy_dist": 10.5}
    ])

    json_path = tmp_path / "data_test.json"
    csv_path = tmp_path / "data_test.csv"

    save_data(test_df, str(json_path), str(csv_path))

    assert json_path.exists(), "Le fichier JSON n'a pas été créé."
    assert csv_path.exists(), "Le fichier CSV n'a pas été créé."

    df_json = pd.read_json(json_path)
    df_csv = pd.read_csv(csv_path)
    assert not df_json.empty, "Le fichier JSON est vide."
    assert not df_csv.empty, "Le fichier CSV est vide."
    assert df_csv.equals(test_df), "Le contenu CSV ne correspond pas aux données."
    assert df_json.equals(test_df), "Le contenu JSON ne correspond pas aux données."
