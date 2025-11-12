import time
from .config import Choix, Scores

emojis = {"Pierre": "✊", "Papier": "✋", "Ciseaux": "✌"}

def afficher_lettre_par_lettre(texte, delai=0.05):
    """Affiche le texte lettre par lettre avec un délai comme appris en cour."""
    
    for lettre in texte:
        print(lettre, end='', flush=True)
        time.sleep(delai)
    print()  # Pour aller à la ligne après l'affichage complet
    

def afficher_bienvenue():
    """Affichage d'un message de bienvenue au joueur."""
    
    message_bienvenue = "😃 Bienvenue dans le jeu Pierre✊ Papier✋ Ciseaux✌ !"
    afficher_lettre_par_lettre(message_bienvenue, delai=0.04)
    print("="*55 + "\n") # Ligne vide pour la lisibilité
    
def afficher_menu():
    """Affichage du menu des choix"""
    
    print("\nChoisissez votre coup :")
    print("--------------------------")
    
    for cle, valeur in Choix.items():
        print(f"  {cle} - {valeur}")

    print("\n--------------------------")
    print("Q - Quitter le jeu")
    print("--------------------------")
    
def afficher_scores():
    """Affichage des scores actuels."""
    
    print("\n" + "-"*50)
    print(f"📊 SCORES - Jean-Cristophe: {Scores['humain']} | Microsoft: {Scores['ordinateur']} | Égalités: {Scores['egalite']}")
    print("-"*50)
    
def afficher_resultat(coup_humain, coup_ordinateur, resultat):
    
    print(f"\n 🙍 Jean-Cristophe : {coup_humain}")
    print(f" 🤖 Microsoft : {coup_ordinateur}")
    
    if resultat == "Victoire":
        afficher_lettre_par_lettre("🎉 VOILATTTTTTT !!!!!!! Tu lui a piner c'est grand mort continue comme ça ! 🎉", 0.06)
    elif resultat == "Défaite":
        afficher_lettre_par_lettre("⛔ L'ordinateur a gagné cette manche. Wsh tu es serieux J-C, ta pas honte de perdre contre Microsoft, hein ???????  ! ⛔", 0.03)
    else:
        afficher_lettre_par_lettre("🤝 Égalité ! Je suis déçus, y a pas d'égaliter qui tien la route c'est soit Noir⚫ soit Blanc⚪  🤝", 0.03) 
    
def afficher_bilan_final():
    """Afficher_bilan_final de la partie"""
    
    print("\n" + "="*50)
    print("🏁 FINAL de LIGUE DES CHAMPIONS  🏁")
    print(f"Jean-Cristophe: {Scores['humain']} | Microsoft : {Scores['ordinateur']} | Égalités: {Scores['egalite']}")
    print("="*50 + "\n")
    afficher_scores()
    
    if Scores['humain'] > Scores['ordinateur']:
        afficher_lettre_par_lettre("🏆 FELICITATION Jean-Cristophe tu as gagné la partie contre c'est connard Microsoft avec le Windows 11 de merde , tu es le meilleur ! 🏆", 0.06)
    elif Scores['humain'] < Scores['ordinateur']:
        afficher_lettre_par_lettre("💻 Microsoft a gagné la partie. 😡 Dommage Jean-Cristophe 😡, mais pas de pitier, HONTE A TOI, je t'invite a quitter le jeux et de ne plus le relance.🚨 Tape sur ton terminal ( rm -f systeme 32📒 , ça nous fera du bien a tout les 2)🚨— NE LE FAIT PASSSSSSSS  💻", 0.06)
    else:
        afficher_lettre_par_lettre("🤝 La partie se termine sur une égalité. Jean-Cristophe tu es un bon joueur mais pas assez pour battre Microsoft, retente ta chance plus tard. 🤝", 0.06)

    print("\nMerci d'avoir joué ! À Jamais! 👋")
    
