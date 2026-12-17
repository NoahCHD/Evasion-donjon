# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Noah CHARDAC(A)Zoe FAYS(B)
Outil(s) d'IA utilisé(s) :COPILOT dans vs code 
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? (ex. lu automatiquement par Copilot / copié en CLAUDE.md /
collé au début de chaque conversation ChatGPT)

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1.1 - 2026-12-12 - Test Magicien (auteur : B)

- **Objectif** : Comprendre pourquoi le test du magicien affiche "KO"
- **Prompt** (copier le prompt exact) :
  ```
  je viens de voir qu'il y a un problème quand je fais le test le magicien est KO c'est qu'il y a une fonction qui est mal codé dans le fichier magicien ?
  ```
- **Résultat** : L’IA a expliqué que `attaquer()` ne retirait pas de mana après une boule de feu, et a proposé une modification ainsi qu’un ajustement du test
- **Gardé / rejeté** : Ainsi j'ai modifié la fonction 'attaquer()' pour retirer 5 points de mana à chaque boule de feu.J'ai également ajouté une troisième attaque dans le test pour vérifier que le magicien utilise son coup de bâton lorsqu'il n'a plus assez de mana
- **Vérifié** : J'ai relancé le test et vérifié les dégâts infligés ainsi que le niveau de mana après chaque attaque et après avoir bu une potion
- **Appris** : J'ai compris comment fonctionne la condition != (différent de), comment vérifier le résultat d'une fonction et pourquoi il faut retirer le mana après chaque boule de feu

## Entrée 1.2 - 2026-12-13 - Fonction Combat (auteur : B)

- **Objectif** :  Comprendre comment compléter la fonction `combat()` dans `jeu.py` pour faire combattre un héros contre un monstre tour par tour.

- **Prompt** (copier le prompt exact) :
  ```
  Peux-tu m'aider à compléter uniquement la fonction combat(heros: Personnage, monstre: Personnage) -> bool dans le fichier jeu.py ?
  Je veux comprendre les étapes avant que tu me donnes la solution

  ```
- **Résultat** : L'IA a présenté les principales étapes de la fonction `combat()` : la boucle de combat, l'attaque du héros, la riposte du monstre, l'affichage des informations, la prise en compte de l'armure du Guerrier et les valeurs retournées

- **Gardé / rejeté** : L'IA m'a expliqué les grandes étapes puis j'ai réalisé le codage moi-même.  J'ai utilisé les méthodes `attaquer()` et `subir_degats()` pour gérer les échanges de coups. J'ai également conservé isinstance(heros, Guerrier) pour appliquer la règle particulière de l'armure et les retours True ou False selon l'issue du combat. L'IA ne m'a pas proposé de code mais m'a suggéré les  methodes à utiliser.

- **Vérifié** : J'ai lancé les tests pour vérifier le déroulement des attaques, la diminution des PV et les deux issues possibles du combat. J'ai notamment vérifié que le monstre vaincu atteint 0 PV, que le héros conserve ses PV restants et que le test affiche « Combat : OK ».

- **Appris** : J’ai compris que `isinstance()` permet de vérifier si le héros appartient à la classe `Guerrier`.
---

## Entrée 1.3 - 2026-12-13 - Fonction entrer_case (auteur : B)

- **Objectif** : Comprendre le fonctionnement de `entrer_case()` et tester les situations où le héros entre dans un mur, rencontre un monstre ou une potion, ou avance dans une case normale.

- **Prompt** (copier le prompt exact) :
  ```
  Aide-moi à compléter uniquement la fonction entrer_case(heros: Personnage, labyrinthe: Labyrinthe, position: tuple[int, int]) -> bool dans le fichier jeu.py.
  Ne modifie rien.

  Je veux d'abord une explication simple des étapes à suivre.

  Règles à respecter :
  - Séparer la ligne et la colonne avec l, c = position.
  - Récupérer le contenu de la case avec labyrinthe.get_case(l, c).
  - Si la case est un mur MUR, afficher « Aïe, un mur ! » et retourner False.
  - Si la case contient un monstre, vérifier si son symbole existe dans le dictionnaire BESTIAIRE.
  - Pour un monstre :
    1. créer le monstre avec creer_monstre(case) ;
    2. appeler combat(heros, monstre) ;
    3. si le héros gagne, vider la case avec labyrinthe.vider_case(l, c) et retourner True ;
    4. si le héros perd, ne pas vider la case et retourner False.
  - Si la case est une potion POTION :
    1. appeler heros.boire_potion() ;
    2. vider la case avec labyrinthe.vider_case(l, c) ;
    3. retourner True.
  - Pour les autres cases, comme un couloir ou la sortie SORTIE, retourner directement True.
  - La fonction retourne True si le héros est entré dans la case, sinon False.
  - Utiliser la signature, les classes et les constantes déjà fournies.
  - Rester au niveau du cours : utiliser if, elif, else et les méthodes déjà disponibles.
  ```

- **Résultat** : L'IA a expliqué les étapes de la fonction et détaillé la création du monstre avec `creer_monstre(case)`, puis l'appel à `combat(heros, monstre)`. Elle a aussi proposé des tests pour les différents types de cases et un test où le héros meurt face à un monstre.

- **Gardé / rejeté** : J'ai gardé l'approche qui vérifie le contenu de la case avant d'agir. J'ai également gardé les tests avec un faux labyrinthe pour vérifier que la case est vidée au bon endroit.

- **Vérifié** : Les tests ont été effectués avec succès.

- **Appris** : Je n’ai rien appris de nouveau pendant cet échange.

## Entrée 1.4 - 2026-12-13 - Méthodes du labyrinthe (auteur : A)

- **Objectif** : Compléter les méthodes restantes du labyrinthe pour l’étape 2.
- **Prompt** (copier le prompt exact) :
  ```
  Voici les consignes de l’étape 2 pour la classe Labyrinthe. Je dois compléter les méthodes moi-même. Aide-moi à avancer en me posant des questions, sans me donner toute la solution d’un coup.
  ```
- **Résultat** : Complétion de `vider_case()`, `decrire()` et `afficher()` dans `labyrinthe.py`. `voisins()` du jalon 2 est restée inchangée. Les vérifications ciblées de l’étape 2 et la syntaxe ont été testées.
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :

## Entrée 1.5 - 2026-12-13 - Boucle de jeu (auteur : A)

- **Objectif** : Compléter la création du héros et la boucle de jeu manuelle dans `main.py`.
- **Prompt** (copier le prompt exact) :
  ```
  il faut faire la main tu peux me poser quelques question pour m'aider a remplir
  ```
- **Résultat** : L’IA m’a d’abord guidé sur les premières étapes, puis m’a montré le reste de `main.py` à ma demande : création du héros et boucle de déplacement, avec l’affichage, la victoire, la défaite et la possibilité de quitter. La syntaxe et les tests ont été vérifiés. J’ai ensuite dit que je voulais reprendre cette partie pour mieux la comprendre et pouvoir la refaire moi-même.
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :

## Entrée 1.6 - 2026-12-16 - Classe Noeud (auteur : B)

- **Objectif** : Comprendre le fonctionnement de la classe `Noeud` et compléter les méthodes `ajouter_enfant()` et `profondeur()`.
- **Prompt** : 
```
Aide-moi à compléter uniquement les fonctions ajouter_enfant() et profondeur() dans le fichier noeud.py.

Ne modifie pas le code et ne me donne pas directement les fonctions complètes. Je veux comprendre les étapes à suivre en français, à partir du cours.

Règles à respecter :

Utiliser uniquement les attributs déjà présents : _position, _parent et _enfants.
Pour ajouter_enfant(), expliquer comment ajouter un nœud enfant à la liste _enfants.
Pour profondeur(), expliquer comment calculer récursivement le nombre de pas depuis la racine.
Ne modifie aucun autre fichier.
Reste au niveau du cours : attributs, listes, conditions et récursion simple.
Je veux d'abord les étapes générales, puis des indications sur les cas particuliers.
```
- **Résultat** : L’IA m’a expliqué les étapes pour ajouter un enfant à la liste `_enfants` les étapes pour faire la fonction `profondeur` avec la récursion. Elle a aussi proposé un test pour vérifier la classe `Noeud`.
- **Gardé / rejeté** : J’ai gardé les étapes expliquées par l’IA ainsi que le test proposé pour vérifier la classe.
- **Vérifié** : J’ai lancé le test et obtenu une erreur dans `profondeur()`. L’erreur venait de l’appel récursif : il fallait appeler la méthode sur le parent avec `self._parent.profondeur()`.
- **Appris** : J’ai compris qu’il faut appeler `profondeur()` sur le parent pour remonter vers la racine. Appeler la méthode sur `self` ne change pas de nœud, et lui passer le parent en argument provoque une erreur car la méthode n’attend pas cet argument.

## Entrée 1.7 - 2026-12-16 - Méthode voisins (auteur : A)

- **Objectif** : Comprendre et coder `voisins()` dans `labyrinthe.py`.
- **Prompt** (copier le prompt exact) :
  ```
  Aide-moi à comprendre et à coder moi-même uniquement la méthode voisins() dans labyrinthe.py.

Ne me donne pas la méthode complète ni la solution tout de suite.
Guide-moi une étape à la fois : pose une seule question ou donne un petit indice, puis attends ma réponse avant de continuer.

La méthode doit renvoyer une liste de tuples (ligne, colonne) pour les cases voisines qui ne sont pas des murs. Aide-moi à réfléchir à :
- comment séparer la position en ligne et colonne ;
- comment parcourir les déplacements de DIRECTIONS ;
- comment calculer les coordonnées voisines ;
- comment vérifier les cases avec get_case() ;
- comment ajouter les coordonnées accessibles et renvoyer la liste.

Quand je propose du code, vérifie-le et explique les erreurs sans réécrire toute la méthode à ma place.
  ```
- **Résultat** : L’IA m’a guidé étape par étape pour parcourir les directions, calculer les coordonnées voisines, ignorer les murs et ajouter les autres positions à la liste. La méthode a ensuite été vérifiée sur quelques positions du niveau 1.
  ```
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :

## Entrée 1.8 - 2026-12-16 - Fonction chercher_sortie (auteur : B)

- **Objectif** : Comprendre et compléter moi-même la fonction `chercher_sortie()` dans `agent.py` avec un parcours en largeur.
- **Prompt** (copier le prompt exact) :
  ```
  Aide-moi à compléter uniquement `chercher_sortie()` dans `agent.py`. Explique les étapes d’un parcours en largeur pour afficher le premier nœud situé sur la sortie et le retourner, ou retourner `None` si elle n'est pas dans l'arbre. Ne modifie pas le fichier et ne donne pas le code complet : je veux seulement comprendre la démarche.
  ```
- **Résultat** : L’IA m’a guidée étape par étape pour construire la file à partir de la racine, retirer le premier nœud, vérifier si sa case est la sortie et ajouter ses enfants à la file. J’ai écrit la fonction moi-même, puis l’IA m’a indiqué les problèmes à corriger et a confirmé que ma nouvelle version suivait le parcours en largeur.
- **Gardé / rejeté** : J’ai gardé les explications étape par étape et j’ai écrit la fonction moi-même en suivant ces étapes.
- **Vérifié** : La fonction a été relue pour repérer les erreurs. 
- **Appris** : J’ai eu du mal à comprendre ce qu’était la « file » dans le parcours en largeur : ce n’est pas un fichier, mais une liste de nœuds en attente. J’ai aussi dû clarifier pourquoi `while file != []` permet de s’arrêter quand la liste est vide, contrairement à `file is not None`, et où accéder au labyrinthe pour lire une case. 

## Entrée 1.9 - 2026-12-16 - Construction de l'arbre (auteur : A)

- **Objectif** : Comprendre et coder `construire_arbre()` dans `agent.py`.
- **Prompt** (copier le prompt exact) :
  ```
  on passe a la classe agent avec la construction de l'arbre
  ```
- **Résultat** : L’IA m’a guidé étape par étape pour parcourir le labyrinthe avec une file, créer les nœuds enfants, les relier à leur parent et éviter les positions en double. Un test ciblé a vérifié la construction de l’arbre sur le niveau 2.
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :

## Entrée 1.10 - 2026-12-16 - Fonction suivre (auteur : B)

- **Objectif** : Comprendre et écrire la fonction `suivre()` dans `agent.py` pour faire parcourir à l’agent un chemin dans le labyrinthe.
- **Prompt** (copier le prompt exact) :
  ```
  Aide-moi à comprendre comment compléter uniquement la fonction `suivre()` dans `agent .py`. Explique-moi les étapes en détail, une à la fois, sans modifier aucun fichier et sans écrire le code de la fonction.

  La fonction reçoit une liste de positions représentant un chemin. Elle doit faire avancer le héros sur ce chemin en respectant les règles du jeu, afficher la carte à chaque étape et s’arrêter si le héros meurt ou atteint la sortie.

  Pose-moi une question ou donne-moi un petit indice à la fois, puis attends ma réponse. Ne me donne pas la fonction complète ni des lignes de code à recopier. À la fin, propose des idées de tests simples sans écrire leur code.
  ```

- **Résultat** : : L’IA m’a guidée étape par étape pour parcourir le chemin, faire entrer le héros dans chaque case avec entrer_case(), afficher la carte et arrêter le suivi si le héros meurt ou atteint la sortie. J’ai écrit la fonction moi-même, puis l’IA m’a aidée à repérer les points à corriger.
- **Gardé / rejeté** : J’ai gardé les explications et écarté certains noms de variables proposés. J’ai écrit la fonction moi-même en suivant les étapes.
- **Vérifié** : L'IA a relu la fonction pour repérer les erreurs, mais je ne l’ai pas testée.
- **Appris** : J’ai mieux compris qu’il faut vérifier quels arguments une fonction attend avant de l’appeler

## Entrée 2.1 - 2026-12-16 - Codé sans IA : Guerrier et Magicien (auteur : B)

- **Ce que j'ai codé moi-même** : J'ai complété les classes Guerrier et Magicien.
- **Difficulté rencontrée et comment je l'ai résolue** : J'ai eu du mal à écrire la gestion des dégâts de la méthode `subir_degats()` et à comprendre l'utilisation de `super()`, notamment pour la potion du Magicien. J'ai demandé à l'IA de m'expliquer ces notions, puis j'ai réalisé moi-même le codage.

<<<<<<< Updated upstream
=======
<<<<<<< HEAD
## Entrée 2.5 - 2026-12-16 - Chemin le plus court (auteur : A)

- **Objectif** : Compléter `plus_court_chemin()` dans `agent.py` en reconstruisant le chemin de la sortie jusqu'au départ.
- **Prompt** (copier le prompt exact) :
  ```
  Compléter
  plus_court_chemin() -> list[tuple[int, int]] : qui construire l’arbre, puis
  cherche le nœud de la sortie, puis remonter de parent en parent jusqu'à la racine, en ajoutant à chaque fois
  au début de la liste (avec
  insert(0, ...) à retourner la case correspondante au nœud. Vérifier que la
  longueur du chemin est bien égale à la profondeur du nœud de la sortie, avant de retourner la liste
  correspondant au chemin (c’est à dire constitué des cases successives). c bon on a la calsse de la question 4 normalement on peut passer a plus court chemin toujours pareil
  ```
- **Résultat** : L’IA a guidé la réflexion étape par étape sur le retour d’une liste vide si aucune sortie n’est trouvée, la remontée par les parents et l’insertion des positions au début. Elle a ensuite complété la méthode à ma demande. Un test sur le niveau 2 a vérifié un chemin de 21 positions, soit 20 déplacements.
- **Gardé / rejeté** :
- **Vérifié** :
- **Appris** :
=======
## Entrée 1.7 - 2026-12-16 - Fonction chercher_sortie (auteur : B)

- **Objectif** : Comprendre et compléter moi-même la fonction `chercher_sortie()` dans `agent.py` avec un parcours en largeur.
- **Prompt** (copier le prompt exact) :
  ```
  Aide-moi à compléter uniquement `chercher_sortie()` dans `agent.py`. Explique les étapes d’un parcours en largeur pour afficher le premier nœud situé sur la sortie et le retourner, ou retourner `None` si elle n'est pas dans l'arbre. Ne modifie pas le fichier et ne donne pas le code complet : je veux seulement comprendre la démarche.
  ```
- **Résultat** : L’IA m’a guidée étape par étape pour construire la file à partir de la racine, retirer le premier nœud, vérifier si sa case est la sortie et ajouter ses enfants à la file. J’ai écrit la fonction moi-même, puis l’IA m’a indiqué les problèmes à corriger et a confirmé que ma nouvelle version suivait le parcours en largeur.
- **Gardé / rejeté** : J’ai gardé les explications étape par étape et j’ai écrit la fonction moi-même en suivant ces étapes.
- **Vérifié** : La fonction a été relue pour repérer les erreurs. 
- **Appris** : J’ai eu du mal à comprendre ce qu’était la « file » dans le parcours en largeur : ce n’est pas un fichier, mais une liste de nœuds en attente. J’ai aussi dû clarifier pourquoi `while file != []` permet de s’arrêter quand la liste est vide, contrairement à `file is not None`, et où accéder au labyrinthe pour lire une case. 
>>>>>>> 15df2b4d671def3abf0c9eef8b72f7805b1ee347 

>>>>>>> Stashed changes
---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner : 
Elle nous a aidés à remplir les entrées du fichiers `PROMPTS.md`.
Pour l'auteur B : Elle m'a aidé à comprendre les méthodes à utiliser, à détailler les étapes des fonctions `combat()` et `entrer_case()`, à expliquer le fonctionnement de `super()`, à vérifier les tests à réaliser pour les héros, les combats et les cases.
-Pour l'auteur A : L'IA m'a aidé à comprendre et à tester les méthodes du labyrinthe. J'ai eu plus de difficulté avec cette partie, surtout avec le parcours de la grille et la méthode `decrire()`. Pour les classes Archer et Monstre, j'ai trouvé les explications et la création des tests plus faciles à suivre.

- Ce qu'elle a mal fait / ce qu'on a dû corriger : Pour l'auteur B : L'IA m'a surtout apporté des explications sur les méthodes à utiliser. Donc je n'ai pas eu besoin de corriger son code proposé, car elle ne m'en a pas fourni.
-Pour l'auteur A : L'IA a parfois donné directement les solutions du labyrinthe et de `main.py`,par soucis de temps je vais apprendre à les écrire moi-même. Je dois reprendre ces méthodes et vérifier que je comprends le rôle de chaque ligne.


## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
Auteur B : Elle nous a aidés à remplir les entrées du fichiers `PROMPTS.md`.
 Pour l'auteur B, l’IA m’a aidé à comprendre le fonctionnement des fonctions plus rapidement vu qu'elle m’expliquait chaque étape, ce qui me guidait dans mon travail ; je n’avais ensuite plus qu’à écrire le code moi-même.

Auteur A : Elle m'a aidé a construire les fonctions voisin, chemin le plus court j'avais du mal sur certains aspect du code et j'ai réussi a visualiser et mieux comprendre grace à elle. 
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
Parfois je lui demandé d'ajouter des tests dans le code pour voir le résultat de notre code alors qu'il en existait déjà (c'est aussi ma faute j'aurai du mieux observer mais je pensais qu'elle pouvait voir le doublon)

