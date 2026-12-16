from personnage import Personnage


class Magicien(Personnage):
    """Lance une boule de feu (12 dégâts, coûte 5 de mana). Sans assez de mana : coup de bâton (2 dégâts)."""

    def __init__(self, nom: str, pv: int, mana: int) -> None:
        super().__init__(nom, pv)       # le parent s'occupe du nom et des PV
        self._mana: int = mana
        # Le mana de départ sert aussi de limite après une potion.
        self._mana_max: int = mana
        # À COMPLÉTER : attributs _mana et _mana_max (le mana de départ est aussi le maximum)
        

    def get_mana(self) -> int:
        return self._mana
        # À COMPLÉTER  

    def attaquer(self) -> int:
        # Sans assez de mana, le magicien attaque avec son bâton sans en dépenser.
        if self._mana < 5:
            degats = 2
        else :
            # La boule de feu coûte 5 points de mana.
            degats = 12
            self._mana -= 5
        return degats
            # À COMPLÉTER
        

    def boire_potion(self) -> None:
        # La potion soigne le héros et restaure aussi le mana au maximum.
        super().boire_potion()
        self._mana = self._mana_max# À COMPLÉTER : comme tout le monde (appeler la méthode du parent)... ET le mana revient au maximum
       
    def __str__(self) -> str:
        # Affiche ensemble les points de vie et le mana du magicien.
        return f"{self._nom} : {self._pv}/{self._pv_max} PV et {self._mana} de mana"
      # Exemple : "Merlin (30/30 PV) [40 mana]"
        # À COMPLÉTER
        
