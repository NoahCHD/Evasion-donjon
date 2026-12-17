"""JALON 2 : un agent qui connaît toute la carte et joue tout seul (toujours un Guerrier)."""
import math
import time

from guerrier import Guerrier
from monstre import BESTIAIRE, creer_monstre
from labyrinthe import Labyrinthe, POTION, SORTIE
from jeu import entrer_case
from noeud import Noeud


class Agent:
    def __init__(self, heros: Guerrier, labyrinthe: Labyrinthe) -> None:
        self._heros: Guerrier = heros
        self._labyrinthe: Labyrinthe = labyrinthe

    def construire_arbre(self) -> Noeud:
        """Construit l'arbre des chemins, niveau par niveau, à partir du départ (la racine).
        Chaque case n'apparaît qu'UNE fois dans l'arbre (voir le pseudo-code dans le sujet).
        Étape 6 : les cases dont le symbole est dans `eviter` sont traitées comme des murs."""
        # Le départ forme la racine ; la liste garde la trace des positions déjà ajoutées.
        racine = Noeud(self._labyrinthe.get_depart())
        deja_dans_arbre: list[tuple[int, int]] = [racine.get_position()]
        file: list[Noeud] = [racine]

        # Explore les cases par niveaux grâce à une file FIFO.
        while len(file) != 0:
            courant = file.pop(0)
            for position_voisine in self._labyrinthe.voisins(courant.get_position()):
                if position_voisine not in deja_dans_arbre:
                    # Chaque nouvelle case devient un enfant du nœud depuis lequel on l'a découverte.
                    enfant = Noeud(position_voisine, courant)
                    courant.ajouter_enfant(enfant)
                    file.append(enfant)
                    deja_dans_arbre.append(position_voisine)
        return racine

    def chercher_sortie(self, racine: Noeud) -> Noeud | None:
        """Parcours en largeur de l'arbre, comme affichage_largeur() au TD9-10, mais au lieu d'afficher
        chaque nœud, on s'arrête au premier nœud qui est sur la SORTIE et on le retourne.
        None si la sortie n'est pas dans l'arbre."""
        # La file contient les nœuds à visiter dans l'ordre du parcours en largeur.
        file = [racine]
        while file != [] :
            # On visite le premier nœud ajouté à la file.
            noeud = file.pop(0)
            position = noeud.get_position()
            ligne, colonne = position
            contenu = self._labyrinthe.get_case(ligne, colonne)
            if contenu == SORTIE:
                return noeud
            # Les enfants seront visités après les autres nœuds déjà dans la file.
            for enfant in noeud.get_enfants():
                file.append(enfant)
        return None
            




    def plus_court_chemin(self) -> list[tuple[int, int]]:
        """Construit l'arbre, cherche le nœud de la sortie, puis remonte de parent en parent
        jusqu'à la racine. Retourne la liste des positions, du départ à la sortie ([] si pas de chemin)."""
        # Construit l'arbre puis récupère le nœud de sortie trouvé par le parcours en largeur.
        racine = self.construire_arbre()
        sortie = self.chercher_sortie(racine)
        if sortie is None:
            return []

        # Remonte vers la racine ; insert(0, ...) remet les positions dans l'ordre départ-sortie.
        chemin: list[tuple[int, int]] = []
        courant: Noeud | None = sortie
        while courant is not None:
            chemin.insert(0, courant.get_position())
            courant = courant.get_parent()

        # La profondeur compte les déplacements ; le chemin contient aussi la position de départ.
        assert len(chemin) - 1 == sortie.profondeur()
        return chemin

    def suivre(self, chemin: list[tuple[int, int]], pause: float = 0.2) -> None:
        """Joue le chemin pour de vrai, case par case, avec entrer_case() (les mêmes règles que le joueur),
        en affichant toute la carte à chaque pas (time.sleep(pause) pour avoir le temps de voir).
        S'arrête si le héros meurt ou atteint la sortie."""
        position = self._labyrinthe.get_depart()
        # Le chemin commence au départ : le héros s'y trouve déjà, donc on démarre à l'étape suivante.
        cpt = 1
        while cpt < len(chemin):
            if self._heros.est_vivant():
                destination = chemin[cpt]
                # Les règles du jeu décident si le héros peut entrer dans cette case.
                if entrer_case(self._heros, self._labyrinthe, destination) is True :
                        position = destination
                        l, c = position
                        self._labyrinthe.afficher(position)
                        time.sleep(pause)
                        contenu = self._labyrinthe.get_case(l, c)
                        if contenu == SORTIE:
                            return
                else :
                    return
            else:
                return
            # Passe à la prochaine position du chemin.
            cpt += 1

        # À COMPLÉTER
        

    # ---------------- Étape 6 : le chemin sûr ----------------

    def pertes_au_pire(self, symbole: str) -> int:
        """PV perdus par le guerrier contre ce monstre si le monstre frappe toujours au maximum.
        Le guerrier frappe en premier : il lui faut tours = math.ceil(pv_du_monstre / force) coups,
        donc le monstre riposte (tours - 1) fois, de (degats_max - armure) à chaque fois (jamais négatif).
        Exemple : contre un Dragon -> 35."""
        monstre = creer_monstre(symbole)
        # À COMPLÉTER
        pass

    def pv_au_pire(self, chemin: list[tuple[int, int]]) -> int:
        """PV restants à la sortie si on suit ce chemin « au pire » :
        un monstre enlève ses pertes au pire, une potion rend 15 PV (sans dépasser le maximum).
        Retourne 0 si le guerrier meurt en route."""
        # À COMPLÉTER
        pass
