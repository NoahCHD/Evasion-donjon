import os

from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console()   # pour que les couleurs marchent dans le terminal Windows

# Les symboles de la carte
MUR = "#"
VIDE = "."
DEPART = "H"
SORTIE = "S"
POTION = "P"

# touche -> (nom de la direction, déplacement en ligne, déplacement en colonne)
DIRECTIONS: dict[str, tuple[str, int, int]] = {
    "z": ("nord", -1, 0),
    "s": ("sud", 1, 0),
    "q": ("ouest", 0, -1),
    "d": ("est", 0, 1),
}


class Labyrinthe:
    """Une grille de caractères lue dans un fichier texte (voir le dossier niveaux/).
    Une position est un tuple (ligne, colonne) ; la case en haut à gauche est (0, 0)."""

    def __init__(self, chemin_fichier: str) -> None:
        # chemin pris depuis le dossier de ce fichier : marche même si Python est lancé ailleurs
        chemin_fichier = os.path.join(os.path.dirname(os.path.abspath(__file__)), chemin_fichier)
        self._grille: list[list[str]] = []
        # Chaque ligne du fichier devient une ligne de caractères dans la grille.
        with open(chemin_fichier, encoding="utf-8") as fichier:
            for ligne in fichier:
                if ligne.strip() != "":                          # on ignore les lignes vides
                    self._grille.append(list(ligne.rstrip("\n")))  # une ligne = une liste de caractères
        self._depart: tuple[int, int] = (0, 0)
        # Repère H, mémorise ses coordonnées, puis transforme la case en couloir.
        for ligne in range(len(self._grille)):
            for colonne in range(len(self._grille[ligne])):
                if self._grille[ligne][colonne] == DEPART:
                    self._depart = (ligne, colonne)
                    self._grille[ligne][colonne] = VIDE

    def get_depart(self) -> tuple[int, int]:
        return self._depart

    def get_case(self, l: int, c: int) -> str:
        """Le contenu de la case (l, c). En dehors de la grille : on fait comme si c'était un mur."""
        # Une position hors de la grille est considérée comme un mur.
        if l < 0 or l >= len(self._grille):
            return MUR
        if c < 0 or c >= len(self._grille[l]):
            return MUR
        return self._grille[l][c]
        

    def vider_case(self, l: int, c: int) -> None:
        """La case devient un couloir (monstre vaincu, potion bue)."""
        self._grille[l][c] = VIDE

    def decrire(self, position: tuple[int, int]) -> None:
        """Vue du héros, qui ne voit que immédiatement autour de sa case. Exemple d'affichage :
        Les passages possibles sont : nord, sud."""
        ligne, colonne = position
        passages: list[str] = []
        # Calcule chaque case adjacente et garde les directions qui ne mènent pas à un mur.
        for nom, deplacement_ligne, deplacement_colonne in DIRECTIONS.values():
            case_voisine = self.get_case(
                ligne + deplacement_ligne,
                colonne + deplacement_colonne,
            )
            if case_voisine != MUR:
                passages.append(nom)
        print("Les passages possibles sont : " + ", ".join(passages))

    def afficher(self, position_heros: tuple[int, int]) -> None:
        """Vue du héros, en mode lumière : affichage de toute la carte, en couleur (héros @ en vert, monstres en rouge...)."""
        # Reconstruit l'affichage ligne par ligne, en colorant le héros et les monstres.
        for ligne in range(len(self._grille)):
            ligne_affichee = ""
            for colonne in range(len(self._grille[ligne])):
                case = self._grille[ligne][colonne]
                if (ligne, colonne) == position_heros:
                    ligne_affichee += Fore.GREEN + "@" + Style.RESET_ALL
                elif case in ("G", "K", "D"):
                    ligne_affichee += Fore.RED + case + Style.RESET_ALL
                else:
                    ligne_affichee += case
            print(ligne_affichee)

    # ---------------- Jalon 2 ----------------

    def voisins(self, position: tuple[int, int]) -> list[tuple[int, int]]:
        """Les cases voisines (nord, sud, ouest, est) qui ne sont pas des murs."""
        ligne, colonne = position
        voisins = []
        # Renvoie les coordonnées des cases adjacentes accessibles, sans modifier la grille.
        for nom, delta_ligne, delta_colonne in DIRECTIONS.values():
            if self.get_case(ligne + delta_ligne, colonne + delta_colonne) != MUR :
                voisins.append((ligne + delta_ligne, colonne + delta_colonne))
        return voisins
