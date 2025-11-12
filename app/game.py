import random
import time
from .config import Choix, Scores, Regles, SCORE_MAX, EGALITE_MAX
from .display import  afficher_menu, afficher_scores, afficher_resultat

def obtenir_coup_ordinateur():
    """Génère un coup aléatoire pour l'ordinateur."""
    return random.choice(list(Choix.values()))

def obtenir_coup_humain():
    """Obtient le Choix du joueur humain."""
    
    while True:
        afficher_menu()
        coup_saisi = input(f"VASY ATTAQUEE JEAN-CRISTOPHE ⚔️: ").upper()
        if coup_saisi == "Q":
            return None
        
        if coup_saisi in Choix:
            return Choix[coup_saisi]
         
        print("⚠️  WARNING: Entrée invalide ! Choisissez 1, 2, 3 ou Q.")
        print()
        print("Quesque tu ne comprends pas dans 1, 2, 3 ou Q tu sais lire ou... c'est comment ????")
        print()
        
        time.sleep(1)
        
def determiner_vainqueur(choix_humain, choix_ordinateur):
    """Détermine qui gagne selon les régles."""
    
    if choix_humain == choix_ordinateur:
        return "Égalité"
    
    for gagnant, perdant in Regles:
        if choix_humain == gagnant and choix_ordinateur == perdant:
            return "Victoire"
        if choix_ordinateur == gagnant and choix_humain == perdant:
            return "Défaite"
        
    
def mettre_a_jour_scores(resultat):
    """Met à jour les scores en fonction du résultat."""
    
    if resultat == "Victoire":
        Scores['humain'] += 1 #Ajout du score humain de +1  
    elif resultat == "Défaite":
        Scores['ordinateur'] += 1 #Ajout du score ordinateur de +1
    else:
        Scores['egalite'] += 1 #Ajout du score egalite de -1, car c'est sois Blanc OU Noir *
        
def jouer_un_tour ():
    Choix_humain = obtenir_coup_humain()

    if Choix_humain is None:
        return False  # L'humaine veux ce barrer du jeu car il est nul 
    
    Choix_ordinateur = obtenir_coup_ordinateur()
    resultat = determiner_vainqueur(Choix_humain, Choix_ordinateur)
    
    afficher_resultat(Choix_humain, Choix_ordinateur, resultat)
    mettre_a_jour_scores(resultat)
    afficher_scores()
    if Scores['humain'] >= SCORE_MAX:
        print("\n🏆 Félicitations ! Tu as atteint 5 victoires ! Fin du jeu. 🏆")
        return False
    elif Scores['ordinateur'] >= SCORE_MAX:
        print("\n💻 L’ordinateur a atteint 5 victoires ! Fin du jeu. 💻")
        return False
    elif Scores['egalite'] >= EGALITE_MAX:
        print("\n🤝 Trop d'égalités ! La partie se termine automatiquement. 🤝")
        return False
    return True  # Le tour s'est bien déroulé