"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
<<<<<<< Updated upstream
from monstre import Monstre
from jeu import combat, entrer_case
=======
from monstre import creer_monstre
>>>>>>> Stashed changes

print("avec Conan")
conan = Guerrier("Conan", 50, 6)
conan.subir_degats(5)
if conan.get_pv() != 47 :
    print(conan.get_pv())       # l'armure a absorbé 2 dégâts
    print("KO")
conan.subir_degats(1)
if conan.get_pv() != 47 :       # l'armure a tout absorbé 
    print("KO")
conan.subir_degats(100)
if conan.get_pv() != 0 :        # pas de PV négatifs
    print("KO")
if conan.attaquer() != 6 :
    print("KO")

print("avec Merlin")
merlin = Magicien("Merlin", 30, 12)
if merlin.attaquer() != 12:
    print("KO")
if merlin.attaquer() != 12:
    print("KO")
if merlin.attaquer() != 2:     # plus assez de mana : coup de bâton
    print("KO")
merlin.boire_potion()
if merlin.get_mana() != 12:
    print("KO")

print("avec un monstre")
monstre = Monstre("Gobelin", 10, 1, 4)
if monstre.get_pv() != 10:
    print("KO")
if monstre.get_degats_max() != 4:
    print("KO")

'''
print("avec Robin")
robin = Archer("Robin", 40, 1.0, 1)
if robin.get_fleches() != 1:
    print("KO")
if robin.attaquer() != 10:
    print("KO")
if robin.get_fleches() != 0:
    print("KO")
if robin.attaquer() != 2:
    print("KO")
<<<<<<< Updated upstream
'''
print("test du combat")
heros_test = Magicien("Heros", 10, 5)
monstre_test = Monstre("Gobelin ", 15, 4, 4)
resultat = combat(heros_test, monstre_test)
assert resultat is True
assert monstre_test.get_pv() == 0
assert heros_test.get_pv() == 2
print("Combat : OK")

class FauxLabyrinthe:
    def __init__(self, case):
        self.case = case
        self.position_videe = None

    def get_case(self, l, c):
        return self.case

    def vider_case(self, l, c):
        self.case = "."
        self.position_videe = (l, c)
=======
 
print("avec les monstres")
monstres_a_tester = [
    ("G", "Gobelin", 10, 1, 4),
    ("K", "Squelette", 15, 2, 6),
    ("D", "Dragon", 35, 4, 9),
]
for symbole, nom, pv, degats_min, degats_max in monstres_a_tester:
    monstre = creer_monstre(symbole)
    if monstre.get_nom() != nom or monstre.get_pv() != pv:
        print("KO")
    if monstre.get_degats_max() != degats_max:
        print("KO")
    degats = monstre.attaquer()
    if degats < degats_min or degats > degats_max:
        print("KO")
>>>>>>> Stashed changes


print("Test entrer_case : mur")
labyrinthe_test = FauxLabyrinthe("#")
heros_test = Guerrier("Test", 30, 20)
assert entrer_case(heros_test, labyrinthe_test, (2, 3)) is False
assert labyrinthe_test.position_videe is None
print("Mur : OK")


print("Test entrer_case : potion")
labyrinthe_test = FauxLabyrinthe("P")
heros_test = Guerrier("Test", 20, 10)
heros_test.subir_degats(5)
assert entrer_case(heros_test, labyrinthe_test, (2, 3)) is True
assert heros_test.get_pv() == 20
assert labyrinthe_test.case == "."
assert labyrinthe_test.position_videe == (2, 3)
print("Potion : OK")


print("Test entrer_case : monstre")
labyrinthe_test = FauxLabyrinthe("G")
heros_test = Guerrier("Test", 30, 20)
assert entrer_case(heros_test, labyrinthe_test, (2, 3)) is True
assert labyrinthe_test.case == "."
assert labyrinthe_test.position_videe == (2, 3)
print("Monstre : OK")


print("Test entrer_case : sortie")
labyrinthe_test = FauxLabyrinthe("S")
heros_test = Guerrier("Test", 30, 20)
assert entrer_case(heros_test, labyrinthe_test, (2, 3)) is True
print("SORTIE : OK")

print("Test entrer_case : vide")
labyrinthe_test = FauxLabyrinthe(".")
heros_test = Guerrier("Test", 30, 20)
assert entrer_case(heros_test, labyrinthe_test, (2, 3)) is True
print("VIDE : OK")

print("Test entrer_case : le heros meurt contre un monstre")
labyrinthe_test = FauxLabyrinthe("G")
heros_test = Magicien("Test", 1, 0)
assert entrer_case(heros_test, labyrinthe_test, (2, 3)) is False
assert heros_test.get_pv() == 0
assert labyrinthe_test.case == "G"
assert labyrinthe_test.position_videe is None
print("Défaite contre un monstre : OK")

# Jalon 2 : enlever les # devant les lignes suivantes
# print("Jalon 2")
# from labyrinthe import Labyrinthe
# from agent import Agent
# agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
# if agent.pertes_au_pire("D") != 35:
#     print("KO")
# sortie = agent.chercher_sortie(agent.construire_arbre())
# if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
#     print("KO")
# if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
#     print("KO")

print("Fin des tests. Se sont-ils tous bien passés ???")

