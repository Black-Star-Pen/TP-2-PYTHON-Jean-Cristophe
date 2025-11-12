from app.display import afficher_bienvenue, afficher_bilan_final
from app.game import jouer_un_tour

def jeux():
    """Fonction principale du jeu"""
    afficher_bienvenue()
    continuer = True
    while continuer:
        continuer = jouer_un_tour()
    afficher_bilan_final()

if __name__ == "__main__":
    jeux()
