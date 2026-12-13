import random

from personnage import Personnage


class Monstre(Personnage):
    """Un monstre inflige des dégâts aléatoires entre degats_min et degats_max."""

    def __init__(self, nom: str, pv: int, degats_min: int, degats_max: int) -> None:
<<<<<<< Updated upstream
        super().__init__(nom, pv)       # le parent s'occupe du nom et des PV
        self._degats_min : int = degats_min
        self._degats_max : int = degats_max
        

    def get_degats_max(self) -> int:
        return self._degats_max
        # À COMPLÉTER
        

    def attaquer(self) -> int:
        degats = random.randint(self._degats_min, self._degats_max)
        return degats
        # À COMPLÉTER : un nombre entier au hasard entre degats_min et degats_max -> random.randint(a, b)
=======
        super().__init__(nom, pv)
        self._degats_min: int = degats_min
        self._degats_max: int = degats_max
        # À COMPLÉTER
        

    def get_degats_max(self) -> int:
        return self._degats_max# À COMPLÉTER
        

    def attaquer(self) -> int:
        return random.randint(self._degats_min, self._degats_max)# À COMPLÉTER : un nombre entier au hasard entre degats_min et degats_max -> random.randint(a, b)
>>>>>>> Stashed changes
        


# Le bestiaire : symbole sur la carte -> (nom, PV, dégâts min, dégâts max)
BESTIAIRE: dict[str, tuple[str, int, int, int]] = {
    "G": ("Gobelin", 10, 1, 4),
    "K": ("Squelette", 15, 2, 6),
    "D": ("Dragon", 35, 4, 9),
}

# Fonction fournie, pas besoin de la modifier
def creer_monstre(symbole: str) -> Monstre:
    """Crée le monstre correspondant à un symbole de la carte. Exemple : creer_monstre("G") -> un Gobelin."""
    nom, pv, degats_min, degats_max = BESTIAIRE[symbole]
    return Monstre(nom, pv, degats_min, degats_max)
