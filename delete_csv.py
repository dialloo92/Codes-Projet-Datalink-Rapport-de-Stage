import csv
import os
import time

base_dir = os.path.dirname(os.path.abspath(__file__))

nbre_jour_sauvegarde = 30  # Nombre de jours pour conserver les fichiers CSV

def supprimer_csv_anciens(dossier, jours):
    maintenant = time.time()
    for nom_fichier in os.listdir(dossier):
        chemin_fichier = os.path.join(dossier, nom_fichier)
        if os.path.isfile(chemin_fichier) and nom_fichier.endswith('.csv'):
            age_fichier = (maintenant - os.path.getmtime(chemin_fichier)) / (60 * 60 * 24)
            if age_fichier > jours:
                os.remove(chemin_fichier)

DOSSIER = [
    os.path.join(base_dir, "../api_supervision"),
    os.path.join(base_dir, "../API WS"),
    os.path.join(base_dir, "../API SEKOIA"),
    os.path.join(base_dir, "../API ISIALIS"),
]

for dossier in DOSSIER:
    for sous_dossier in os.listdir(dossier):
        chemin_sous_dossier = os.path.join(dossier, sous_dossier)
        if os.path.isdir(chemin_sous_dossier):
            # ➤ On cherche ici les *sous-sous-dossiers*
            for sous_sous_dossier in os.listdir(chemin_sous_dossier):
                chemin_sous_sous_dossier = os.path.join(chemin_sous_dossier, sous_sous_dossier)
                if os.path.isdir(chemin_sous_sous_dossier):
                    supprimer_csv_anciens(chemin_sous_sous_dossier, nbre_jour_sauvegarde)

print(f"✅ Anciens fichiers CSV de plus de {nbre_jour_sauvegarde} jours supprimés dans les sous-sous-dossiers de : {', '.join(DOSSIER)}")
