import requests
import sqlite3
import json
from datetime import datetime
import os

# Configuration
VILLE = "Lille"
LATITUDE = 50.6292
LONGITUDE = 3.0573
DB_PATH = "data/meteo_lille.db"

# Créer le dossier data si il n'existe pas
os.makedirs("data", exist_ok=True)

def creer_base():
    """Créer la table si elle n'existe pas encore"""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS meteo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date_heure TEXT,
            temperature REAL,
            humidite REAL,
            vent_kmh REAL
        )
    """)
    conn.commit()
    conn.close()
    print("Base de données prête.")

def collecter_donnees_historiques():
    """Récupérer les 7 derniers jours de données météo"""
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LATITUDE}&longitude={LONGITUDE}"
        f"&hourly=temperature_2m,relativehumidity_2m,windspeed_10m"
        f"&past_days=7&forecast_days=1"
        f"&timezone=Europe/Paris"
    )
    
    print("Appel de l'API Open-Meteo...")
    response = requests.get(url)
    data = response.json()
    
    heures = data['hourly']['time']
    temperatures = data['hourly']['temperature_2m']
    humidites = data['hourly']['relativehumidity_2m']
    vents = data['hourly']['windspeed_10m']
    
    conn = sqlite3.connect(DB_PATH)
    for i in range(len(heures)):
        conn.execute("""
            INSERT INTO meteo (date_heure, temperature, humidite, vent_kmh)
            VALUES (?, ?, ?, ?)
        """, (heures[i], temperatures[i], humidites[i], vents[i]))
    
    conn.commit()
    conn.close()
    print(f"{len(heures)} entrées insérées dans la base.")

# Lancer le pipeline
creer_base()
collecter_donnees_historiques()