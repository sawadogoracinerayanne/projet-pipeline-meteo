import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

os.chdir(r"C:\Users\lapsadmin\OneDrive - JUNIA Grande école d'ingénieurs\Desktop\projet_pipeline")

DB_PATH = "data/meteo_lille.db"

# Lire les données depuis la base
conn = sqlite3.connect(DB_PATH)
df = pd.read_sql("SELECT * FROM meteo ORDER BY date_heure", conn)
conn.close()

df['date_heure'] = pd.to_datetime(df['date_heure'])

# Créer 3 graphiques
fig, axes = plt.subplots(3, 1, figsize=(14, 10))

# Température
df.plot(x='date_heure', y='temperature', ax=axes[0], color='#F44336', linewidth=1.5)
axes[0].set_title('Température à Lille - 7 derniers jours (°C)')
axes[0].set_xlabel('')
axes[0].grid(True, alpha=0.3)

# Humidité
df.plot(x='date_heure', y='humidite', ax=axes[1], color='#2196F3', linewidth=1.5)
axes[1].set_title('Humidité (%)')
axes[1].set_xlabel('')
axes[1].grid(True, alpha=0.3)

# Vent
df.plot(x='date_heure', y='vent_kmh', ax=axes[2], color='#4CAF50', linewidth=1.5)
axes[2].set_title('Vitesse du vent (km/h)')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graphique_meteo.png', dpi=150)
plt.show()
print("Graphique sauvegardé !")