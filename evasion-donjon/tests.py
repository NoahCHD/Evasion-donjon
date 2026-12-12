"""Tests : lancer « python tests.py ». À compléter avec VOS propres tests (au moins un par classe)."""
from guerrier import Guerrier
from magicien import Magicien
from archer import Archer
from monstre import Monstre
from jeu import combat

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

print("test du combat")
heros_test = Magicien("Heros", 10, 5)
monstre_test = Monstre("Gobelin ", 15, 4, 4)
resultat = combat(heros_test, monstre_test)
assert resultat is True
assert monstre_test.get_pv() == 0
assert heros_test.get_pv() == 2
print("Combat : OK")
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
'''
print("avec un monstre")
monstre = Monstre("Gobelin", 10, 1, 4)
if monstre.get_pv() != 10:
    print("KO")
if monstre.get_degats_max() != 4:
    print("KO")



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

