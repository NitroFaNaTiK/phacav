import requests
import pandas as pd

def fetch_trappist_data():
    url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
    
    query = """
    SELECT pl_name, hostname, pl_orbper, pl_rade, pl_bmasse, st_teff, st_rad, st_mass, st_dist
    FROM ps
    WHERE hostname = 'TRAPPIST-1'
    """
    
    params = {
        "query": query,
        "format": "json"
    }
    
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    
    df = pd.DataFrame(data)
    df.to_csv("data/trappist.csv", index=False)
    return df
