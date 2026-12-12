from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        super().__init__(nom, pv)       # le parent s'occupe du nom et des PV
        self._mana: int = mana
        self._mana_max: int = mana
        # À COMPLÉTER : attributs _mana et _mana_max (le mana de départ est aussi le maximum)
        pass

    def get_mana(self) -> int:
        return self._mana
        # À COMPLÉTER
        pass

    def attaquer(self) -> int:
        if self._mana < 5:
            degats = 2
            print("coup de  bâton")
        else :
            degats = 12
            print("boule de feu")
        return degats
            # À COMPLÉTER
        pass

    def boire_potion(self) -> None:
        super().boire_potion()
        self._mana = self._mana_max# À COMPLÉTER : comme tout le monde (appeler la méthode du parent)... ET le mana revient au maximum
        pass

    def __str__(self) -> str:
        print(f"{self._nom} : {self._pv}/{self._pv_max} PV et {self._mana} de mana")
              # Exemple : "Merlin (30/30 PV) [40 mana]"
        # À COMPLÉTER
        pass
