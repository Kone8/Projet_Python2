import requests
import pandas as pd
import time
import sys



API_KEY = '5c25c5d655353335e78611a55775886b'


def check_api_key():
    if not API_KEY:
        print("WARNING: API_KEY is empty. The script will not fetch real OpenWeather data until you add your key.")
    return bool(API_KEY)

print(check_api_key())




def get_city_geoloc(city_name):                                 # Récupère la géolocalisation des villes
    geoloc_data = get_city_name(city_name)
    if geoloc_data:
        lat = geoloc_data[0]['lat']
        lon = geoloc_data[0]['lon']
        return [city_name, lat, lon]
    else:
        return [city_name, None, None]


def get_city_name(city_name, api_key=API_KEY):                  # Vérifie que paris existe ainsi que d'autres données associées
    base_url = "http://api.openweathermap.org/geo/1.0/direct?q="
    complete_url = f"{base_url}{city_name}&limit=1&appid={api_key}"
    response = requests.get(complete_url)
    return response.json()

# print(get_city_geoloc('Saint-Quentin')) Test

city_tab = [                                                    # 35 Grandes Villes en France
    "Paris","Marseille","Lyon","Toulouse","Nice","Nantes","Strasbourg","Montpellier",
    "Bordeaux","Lille","Rennes","Reims","Le Havre","Saint-Étienne","Toulon","Grenoble",
    "Dijon","Angers","Nîmes","Villeurbanne","Clermont-Ferrand","Le Mans","Aix-en-Provence",
    "Brest","Limoges","Tours","Amiens","Perpignan","Metz","Besançon","Orléans","Mulhouse",
    "Caen","Nancy","Rouen"
    ]




data_city = []                                                  # Récupère les géolocalisation des villes dans un tableau
for i in city_tab:
    data_city.append(get_city_geoloc(i))


def export_geolec_to_csv(data_city):                            # Créer un fichier CSV (data_city.csv) avec les données du tableau data_city
    df = pd.DataFrame(data_city)
    df.to_csv("kayak/kayak/data/data_city.csv", index=False)    # Dans le dossier spécifique /data

export_geolec_to_csv(data_city)

