# Journal d'utilisation de l'IA (prompt log) - L'Évasion du Donjon

Binôme : Noah CHARDAC(A)Zoe FAYS(B)
Outil(s) d'IA utilisé(s) :COPILOT dans vs code 
**AGENTS.md donné à l'IA (OBLIGATOIRE)** : comment ? (ex. lu automatiquement par Copilot / copié en CLAUDE.md /
collé au début de chaque conversation ChatGPT)

> Une entrée par échange **significatif** avec l'IA, écrite **au fil de l'eau** et committée avec le code
> concerné. Le plus important : ce que vous avez **gardé**, **rejeté**, **vérifié** et **appris**.
> Signalez aussi ce que vous avez codé **sans IA**.

---

## Entrée 1 - 2026-12-12 - Test Magicien (auteur : B)

- **Objectif** : Comprendre pourquoi le test du magicien affiche "KO"
- **Prompt** (copier le prompt exact) :
  ```
  je viens de voir qu'il y a un problème quand je fais le test le magicien est KO c'est qu'il y a une fonction qui est mal code dans le fichier magicien ?
  ```
- **Résultat** : L’IA a expliqué que `attaquer()` ne retirait pas de mana après une boule de feu, et a proposé une modification ainsi qu’un ajustement du test
- **Gardé / rejeté** : Ainsi j'ai modifié la fonction 'attaquer()' pour retirer 5 points de mana à chaque boule de feu.J'ai également ajouté une troisième attaque dans le test pour vérifier que le magicien utilise son coup de bâton lorsqu'il n'a plus assez de mana
- **Vérifié** : J'ai relancé le test et vérifié les dégâts infligés ainsi que le niveau de mana après chaque attaque et après avoir bu une potion
- **Appris** : J'ai compris comment fonctionne la condition != (différent de), comment vérifier le résultat d'une fonction et pourquoi il faut retirer le mana après chaque boule de feu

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
