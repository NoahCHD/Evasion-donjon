# L'Évasion du Donjon

Projet de Noah CHARDAC (A) 50% et Zoé fays (B) 50%- TD13-16 Structures de données & Algorithmique, EIGSI

## Le jeu
Vous êtes enfermés dans un donjon. Pour en sortir, votre héros (un guerrier, un archer ou un magicien) doit traverser un labyrinthe peuplé de gobelins, de squelettes et de dragons.
On joue à la main, dans le noir (on ne voit que sa case), ou bien en mode lumière 
où toute la carte est visible (on pourra alors l’afficher en entier).
On aura aussi un agent qui connaît la carte joue tout seul. D’abord par le plus court chemin, puis par un chemin sûr.
(À COMPLÉTER : 2 ou 3 phrases sur le but du jeu, les héros, les monstres, l'agent)

## Installation

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Lancer le jeu

    python main.py

## Commandes

z (nord), q (ouest), s (sud), d (est), x (quitter)

## Organisation du code

- `main.py` lance le jeu, propose le héros, le niveau et les modes de jeu, puis gère les déplacements manuels.
- `jeu.py` rassemble les règles communes : combat tour par tour et actions effectuées lorsqu'on entre dans une case.
- `labyrinthe.py` charge la grille depuis un fichier texte, fournit les cases et les affichages en vue locale ou en mode lumière.
- `personnage.py` définit la classe de base abstraite commune à tous les personnages : nom, PV, soins et attaque.
- `guerrier.py` implémente le héros Guerrier, qui frappe avec sa force et réduit les dégâts grâce à son armure.
- `archer.py` implémente le héros Archer, dont les flèches peuvent toucher à distance ou servir à un coup de dague.
- `magicien.py` implémente le héros Magicien, qui lance des boules de feu avec son mana ou utilise son bâton.
- `monstre.py` définit les monstres, leur attaque aléatoire et le bestiaire reliant chaque symbole à ses caractéristiques.
- `noeud.py` définit un nœud de l'arbre des chemins, avec sa position, son parent et ses enfants.
- `agent.py` construit l'arbre des chemins, recherche le plus court chemin jusqu'à la sortie et le fait suivre par l'agent.
- `niveaux/niveau1.txt` et `niveaux/niveau2.txt` contiennent les cartes des deux labyrinthes.
- `tests.py` contient des assertions pour vérifier les nœuds et la construction de l'arbre de l'agent, ainsi que des exemples de tests du jalon 1 qui sont commentés.
