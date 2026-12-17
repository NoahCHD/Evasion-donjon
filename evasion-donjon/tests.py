"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from monstre import Monstre
from jeu import combat, entrer_case
from noeud import Noeud
from agent import Agent
from labyrinthe import SORTIE, VIDE

# TEST JALON 1 #
'''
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
'''

# TEST JALON 2 NOEUD 
racine = Noeud((0, 0))
enfant = Noeud((0, 1), racine)
petit_fils = Noeud((1, 1), enfant)

racine.ajouter_enfant(enfant)
enfant.ajouter_enfant(petit_fils)

assert racine.profondeur() == 0
assert enfant.profondeur() == 1
assert petit_fils.profondeur() == 2
assert racine.get_enfants() == [enfant]
assert enfant.get_enfants() == [petit_fils]

print("Noeud : OK")


#Jalon 2 : enlever les # devant les lignes suivantes
print("Jalon 2")
from labyrinthe import Labyrinthe
from agent import Agent
agent = Agent(Guerrier("Agent", 40, 6), Labyrinthe("niveaux/niveau2.txt"))
if agent.pertes_au_pire("D") != 35:
    print("KO")
sortie = agent.chercher_sortie(agent.construire_arbre())
if sortie is None or sortie.profondeur() != 20:   # la sortie est à 20 pas de la racine
    print("KO")
if len(agent.plus_court_chemin()) - 1 != 20:      # 20 pas
    print("KO")

# TEST CREATION ARBRE
labyrinthe = Labyrinthe("niveaux/niveau2.txt")
agent = Agent(Guerrier("Agent", 40, 6), labyrinthe)
racine = agent.construire_arbre()

assert racine.get_position() == labyrinthe.get_depart()
assert racine.get_parent() is None
print("Construction de l'arbre : OK")

# Démonstration visuelle facultative : décommenter pour voir le héros avancer sur la carte.
#labyrinthe_demo = Labyrinthe("niveaux/niveau2.txt")
#agent_demo = Agent(Guerrier("Demo", 100, 50), labyrinthe_demo)
#chemin_demo = agent_demo.plus_court_chemin()
#agent_demo.suivre(chemin_demo, pause=0.3)

print("Fin des tests. Se sont-ils tous bien passés ???")
