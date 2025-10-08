import tkinter as tk
from PIL import Image, ImageTk
from game import Jeu
import time

jeu = Jeu()

root = tk.Tk()
root.title("Pierre-Papier-Ciseaux")

# Charger images
images = {}
for nom in ["pierre", "feuille", "ciseaux"]:
    img = Image.open(f"assets/{nom}.png").resize((100, 100))
    images[nom] = ImageTk.PhotoImage(img)


result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

score_label = tk.Label(root, text="Score ----> Joueur: 0 | IA: 0", font=("Arial", 12))
score_label.pack(pady=10)

def jouer(coup):
    # Compte à rebours
    for i in range(3, 0, -1):
        result_label.config(text=f"Préparez-vous… {i}")
        root.update()
        time.sleep(0.5)
    
    ia, gagnant, score_joueur, score_ia = jeu.jouer_round(coup)
    result_label.config(text=f"Vous: {coup} | IA: {ia} | Gagnant: {gagnant}")
    score_label.config(text=f"Score -> Joueur: {score_joueur} | IA: {score_ia}")

def reset_game():
    jeu.reset()
    result_label.config(text="")
    score_label.config(text="Score -> Joueur: 0 | IA: 0")

# Boutons avec images
frame = tk.Frame(root)
frame.pack(pady=10)
for nom in ["pierre", "feuille", "ciseaux"]:
    btn = tk.Button(frame, image=images[nom], command=lambda c=nom: jouer(c))
    btn.pack(side="left", padx=10)

# Bouton Rejouer
reset_btn = tk.Button(root, text="Rejouer", font=("Arial", 12), command=reset_game)
reset_btn.pack(pady=10)

root.mainloop()
