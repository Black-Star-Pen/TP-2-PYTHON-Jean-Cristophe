from typing import Dict, List, Tuple

# Dictionnaire des choix possibles
Choix: Dict[str, str] = {
    "1": "Pierre✊",
    "2": "Papier✋",
    "3": "Ciseaux✌",
    
}

# Liste des règles du jeu : (gagnant, perdant)
Regles: List[Tuple[str, str]] = [
    ("Pierre✊", "Ciseaux✌"),   # Pierre bat Ciseaux
    ("Ciseaux✌", "Papier✋"),   # Ciseaux bat Papier
    ("Papier✋", "Pierre✊"),    # Papier bat Pierre
]

# Dictionnaire des scores
Scores: Dict[str, int] = {
    "humain": 0,
    "ordinateur": 0,
    "egalite": 0
}

SCORE_MAX = 5
EGALITE_MAX = 4 



def variables() -> Tuple[Dict[str, str], Dict[str, int], List[Tuple[str, str]]]:
    """Retourne les variables globales du jeu."""
    return Choix, Scores, Regles

