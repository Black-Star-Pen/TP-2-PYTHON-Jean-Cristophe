# TP-2-PYTHON-Jean-Cristophe

# TP Python : Jeu Pierre-Papier-Ciseaux

## 📌 Description

Ce TP consiste à créer un jeu interactif Pierre-Papier-Ciseaux en Python, où un joueur humain affronte l'ordinateur. Le jeu se joue dans le terminal et utilise des affichages dynamiques avec emojis pour rendre l'expérience plus ludique.

Le programme garde le score, affiche les résultats de chaque tour, et s'arrête automatiquement lorsque :

- Le joueur atteint un certain nombre de victoires (SCORE_MAX)
- L'ordinateur atteint un certain nombre de victoires (SCORE_MAX)
- Le nombre d'égalités dépasse une limite (EGALITE_MAX)

## 🧩 Fonctionnalités

- Affichage dynamique lettre par lettre des messages.
- Menu interactif pour choisir entre Pierre, Papier, Ciseaux ou quitter le jeu.
- Mise à jour et affichage des scores après chaque tour.
- Détermination automatique du vainqueur à chaque tour selon les règles classiques :
  - Pierre bat Ciseaux
  - Ciseaux bat Papier
  - Papier bat Pierre
- Limitation du nombre de victoires et égalités pour terminer la partie.

## 📁 Structure du projet

```
TP-Python/
│
├── app/
│   ├── config.py        # Variables globales, règles et scores
│   ├── display.py       # Fonctions d'affichage
│   ├── game.py          # Logique du jeu et tours
│
├── jeux.py              # Script principal pour lancer le jeu
├── README.md            # Ce fichier
```

## ⚙️ Installation & Exécution

1. **Cloner le dépôt** (ou copier les fichiers du TP) :

```bash
git clone <URL_DU_DEPOT>
cd TP-Python
```

2. **Installer Python** si ce n'est pas déjà fait (version 3.10 ou supérieure recommandée).

3. **Lancer le jeu** dans le terminal :

```bash
python jeux.py
```

Le jeu se joue uniquement dans le terminal. Utilisez les touches **1, 2, 3** pour choisir votre coup, ou **Q** pour quitter.

## 🕹️ Exemple de partie

```
😃 Bienvenue dans le jeu Pierre Papier Ciseaux !
Choisissez votre coup :
1 - Pierre
2 - Papier
3 - Ciseaux
Q - Quitter le jeu

VASY ATTAQUEE JEAN-CRISTOPHE ⚔️: 1

🙍 Jean-Cristophe : Pierre✊
🤖 Microsoft : Ciseaux✌
🎉 VOILÀ ! Tu as gagné ce tour ! 🎉
📊 SCORES - Jean-Cristophe: 1 | Microsoft: 0 | Égalités: 0
```

## 📝 Configuration

Dans `config.py`, vous pouvez modifier :

- **SCORE_MAX** : Nombre de victoires nécessaires pour terminer le jeu.
- **EGALITE_MAX** : Nombre maximum d'égalités avant que le jeu se termine.

## 📌 Remarques

- Les emojis sont uniquement utilisés pour l'affichage.
- La logique du jeu se base sur les valeurs textuelles (sans emojis).
- Le jeu se joue dans le terminal et est interactif.