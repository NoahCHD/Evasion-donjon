"""Les règles du jeu, communes au joueur humain (jalon 1) et à l'agent (jalon 2)."""
import time

from personnage import Personnage
from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, MUR, POTION, SORTIE, VIDE


def combat(heros: Personnage, monstre: Personnage) -> bool:
    """Combat automatique au tour par tour : le héros frappe, puis le monstre riposte
    s'il est encore vivant, jusqu'à ce que l'un des deux meure. On affiche chaque coup.
    Retourne True si le héros a gagné.
    Pour un Guerrier, affichez le calcul de l'armure, par exemple :
    Gobelin inflige 3 dégâts - 2 bloqués par l'armure = 1 PV perdus -> Conan (39/40 PV)
    (isinstance(heros, Guerrier) dit si le héros est un Guerrier ; get_armure() donne son armure)."""
    print(f"*** {heros} affronte {monstre} ! ***")
    
    # Le combat continue tant que le héros et le monstre sont vivants.
    while heros._pv > 0 and monstre._pv > 0:
        # Le héros attaque en premier.
        degats = heros.attaquer()
        monstre.subir_degats(degats)
        print(f"{heros} inflige", degats, f"dégats, il reste {monstre._pv} PV au {monstre}")
        if monstre._pv >0:
            # Le monstre riposte seulement s'il a survécu à l'attaque.
            riposte = monstre.attaquer()
            heros.subir_degats(riposte)
            if isinstance(heros, Guerrier):
                print(f"{monstre} inflige", riposte, f" dégats, {heros.get_armure()} bloqués par l'armure, il reste {heros._pv} PV au {heros}")
            else :
                print(f"{monstre} inflige", riposte, f" dégats, il reste {heros._pv} PV au {heros}")
            if heros._pv <= 0 :
                print(f"{heros} est mort")
                return False
        else :
            print(f"{monstre} est mort")
            return True
    



    # À COMPLÉTER
    


def entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool:
    """Le héros veut entrer dans la case `position`. Applique les règles et retourne True
    s'il est entré dans la case :
    - mur : afficher « Aïe, un mur ! », il n'entre pas ;
    - monstre (symbole dans BESTIAIRE => créer le montre) : combat ; s'il gagne, la case est vidée et il entre ;
    - potion : il la boit, la case est vidée, il entre ;
    - sinon (couloir, sortie) : il entre."""
    l, c = position
    case = labyrinthe.get_case(l, c)
    # À COMPLÉTER
    if case == MUR :
        # Un mur bloque le déplacement.
        print("Aïe, un mur !")
        return False
    if case in BESTIAIRE:
        # Le héros doit vaincre le monstre pour entrer dans sa case.
        monstre = creer_monstre(case)
        victoire = combat(heros, monstre)
        if victoire is True:
            labyrinthe.vider_case(l, c)
            return True
        else:
            return False
    if case == POTION:
        # La potion est consommée dès que le héros entre dans sa case.
        heros.boire_potion()
        labyrinthe.vider_case(l, c)
        return True
    if case == SORTIE or case == VIDE :
        return True
    



