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
  je viens de voir qu'il y a un problème quand je fais le test le magicien est KO c'est qu'il y a une fonction qui est mal code dans le fichier magicien ?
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

## Entrée 2 - AAAA-MM-JJ - Codé sans IA : ...

- **Ce que j'ai codé moi-même** :
- **Difficulté rencontrée et comment je l'ai résolue** :

---

## Bilan du jalon 1 (fin du TD13-14)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :

## Bilan du jalon 2 (fin du TD15-16)

- Ce que l'IA nous a fait gagner :
- Ce qu'elle a mal fait / ce qu'on a dû corriger :
