import sqlite3
import requests
import os
from datetime import datetime

os.chdir(r"C:\Users\lapsadmin\OneDrive - JUNIA Grande école d'ingénieurs\Desktop\projet_pipeline")

DB_PATH = "data/meteo_lille.db"
LATITUDE = 50.6292
LONGITUDE = 3.0573

def collecter_maintenant():
    """Collecter la météo actuelle et l'insérer en base"""
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LATITUDE}&longitude={LONGITUDE}"
        f"&current=temperature_2m,relativehumidity_2m,windspeed_10m"
        f"&timezone=Europe/Paris"
    )
    
    response = requests.get(url)
    data = response.json()['current']
    
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        INSERT INTO meteo (date_heure, temperature, humidite, vent_kmh)
        VALUES (?, ?, ?, ?)
    """, (
        datetime.now().strftime('%Y-%m-%dT%H:%M'),
        data['temperature_2m'],
        data['relativehumidity_2m'],
        data['windspeed_10m']
    ))
    conn.commit()
    conn.close()
    print(f"[{datetime.now()}] Données collectées : {data['temperature_2m']}°C")

collecter_maintenant()