import os
import pandas as pd

def save_data(df: pd.DataFrame, json_path: str, csv_path: str) -> None:
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    df.to_json(json_path, orient="records", indent=2)
    df.to_csv(csv_path, index=False)
