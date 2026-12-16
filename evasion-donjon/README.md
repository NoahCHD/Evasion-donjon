# L'Évasion du Donjon

Projet de Noah CHARDAC (A) et Zoé fays (B) - TD13-16 Structures de données & Algorithmique, EIGSI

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
- `tests.py` contient les assertions permettant de vérifier les héros, les combats, les cases du labyrinthe et les éléments du jalon 2.
- `agent.py` contient l'agent automatique du jalon 2 : recherche de chemins, déplacement et calcul des risques.
- `noeud.py` représente un nœud de l'arbre utilisé par l'agent avec sa position, son parent et ses enfants.
- `niveaux/niveau1.txt` décrit la carte du premier niveau avec murs, héros, sortie, potions et monstres.
- `niveaux/niveau2.txt` décrit la carte du second niveau utilisée notamment pour tester l'agent.
- `requirements.txt` liste les dépendances Python nécessaires au projet, principalement `colorama`.
- `PROMPTS.md` conserve le journal des échanges significatifs avec l'IA et les bilans des jalons.
- `AGENTS.md` donne à l'assistant IA les règles pédagogiques et le cadre d'intervention à respecter.
