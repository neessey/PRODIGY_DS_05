import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def executer_task_05():
    # 1. Chargement des données
    file_path = 'accidents_data.csv'
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        try:
            df = pd.read_csv('accidents_data.csv')
        except:
            print("Erreur : Le fichier 'accidents_data.csv' est introuvable.")
            return

    print(f"Données chargées : {len(df)} accidents répertoriés.")

    # 2. Nettoyage et conversion temporelle
    # On s'assure que la colonne Start_Time est au bon format pour extraire l'heure
    if 'Start_Time' in df.columns:
        df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
        df['Hour'] = df['Start_Time'].dt.hour
        
        # Suppression des lignes sans heure valide
        df = df.dropna(subset=['Hour'])

    # 3. Graphique 1 : Distribution par heure
    plt.figure(figsize=(12, 6))
    sns.countplot(data=df, x='Hour', palette='viridis')
    plt.title('Pics horaires des accidents de la route', fontsize=14)
    plt.xlabel('Heure de la journée (0-23h)')
    plt.ylabel('Nombre d\'accidents')
    plt.savefig('accident_hour_dist.png')
    print("Graphique horaire sauvegardé.")

    # 4. Graphique 2 : Impact de la météo
    if 'Weather_Condition' in df.columns:
        plt.figure(figsize=(10, 6))
        # On prend les 8 conditions les plus fréquentes
        top_weather = df['Weather_Condition'].value_counts().head(8)
        sns.barplot(y=top_weather.index, x=top_weather.values, palette='magma')
        plt.title('Impact des conditions météorologiques', fontsize=14)
        plt.xlabel('Nombre d\'accidents')
        plt.savefig('weather_impact.png')
        print("Graphique météo sauvegardé.")

    # 5. Graphique 3 : Analyse Spatiale (Scatter Plot)
    if 'Start_Lng' in df.columns and 'Start_Lat' in df.columns:
        plt.figure(figsize=(10, 10))
        # On utilise une très faible opacité (alpha) pour voir les zones denses
        plt.scatter(df['Start_Lng'], df['Start_Lat'], alpha=0.1, s=1, color='red')
        plt.title('Points Chauds (Hotspots) des Accidents', fontsize=14)
        plt.xlabel('Start_Lng')
        plt.ylabel('Start_Lat')
        plt.savefig('accident_map.png')
        print("Carte des points chauds sauvegardée.")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    executer_task_05()