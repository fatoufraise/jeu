from ai_logic import choisir_coup, enregistrer_coup

def determiner_gagnant(joueur, ia):
    if joueur == ia:
        return "égalité"
    elif (joueur == "pierre" and ia == "ciseaux") or \
         (joueur == "feuille" and ia == "pierre") or \
         (joueur == "ciseaux" and ia == "feuille"):
        return "joueur"
    else:
        return "IA"

class Jeu:
    def __init__(self):
        self.score_joueur = 0
        self.score_ia = 0

    def jouer_round(self, coup_joueur):
        ia = choisir_coup()
        enregistrer_coup(coup_joueur)
        gagnant = determiner_gagnant(coup_joueur, ia)

        if gagnant == "joueur":
            self.score_joueur += 1
        elif gagnant == "IA":
            self.score_ia += 1

        return ia, gagnant, self.score_joueur, self.score_ia

    def reset(self):
        self.score_joueur = 0
        self.score_ia = 0
