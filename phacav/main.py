from Api.nasa_api import fetch_trappist_data

if __name__ == "__main__":
    df = fetch_trappist_data()
    print(df.head())  # Vérification rapide des données récupérées
