import random
import os

historique_file = "data/historique.txt"
historique_joueur = []

# Charger l'historique 
if os.path.exists(historique_file):
    with open(historique_file, "r") as f:
        historique_joueur = [line.strip() for line in f.readlines()]

def choisir_coup():
    if not historique_joueur:
        return random.choice(["pierre", "feuille", "ciseaux"])
    
   
    dernier = historique_joueur[-1]
    if dernier == "pierre":
        return "feuille"
    elif dernier == "feuille":
        return "ciseaux"
    else:
        return "pierre"

def enregistrer_coup(coup_joueur):
    historique_joueur.append(coup_joueur)
    os.makedirs("data", exist_ok=True)
    with open(historique_file, "a") as f:
        f.write(coup_joueur + "\n")
