Projet Tic Tac Toe
Description:
Ce projet consiste à développer un jeu de Tic Tac Toe (Morpion) en Python.
Il s'agit de notre premier projet réalisé ensemble. Le jeu se déroule entre deux joueurs qui jouent à tour de rôle sur une grille de 3 × 3 cases.
Le but du jeu est d'aligner trois symboles identiques (X ou O), horizontalement, verticalement ou en diagonale, afin de remporter la partie.

Auteures
Zahra 
Parastoo <3

Informations sur le projet:
Date de création : 26 novembre 2026
Version : 0.1.0
Langage de programmation : Python

Fonctionnalités:
Le jeu propose les fonctionnalités suivantes :

Affichage d'une grille de jeu de 3 × 3.
Jeu à deux joueurs (Joueur 1 : X et Joueur 2 : O).
Alternance des tours entre les deux joueurs.
Possibilité de choisir une case numérotée de 1 à 9.
Vérification de la validité du choix du joueur.
Vérification des cases déjà occupées.
Détection automatique du gagnant.
Détection de l'égalité lorsque toutes les cases sont occupées et qu'aucun joueur n'a gagné.


Technologies utilisées
Python 3 : langage de programmation utilisé pour développer le jeu.
Terminal / Console : interface utilisée pour jouer.

Installation et lancement
Télécharger le projet

Cloner le dépôt Git :
bash
git clone URL_DU_PROJET

Accéder au dossier
bash
cd nom-du-projet


Lancer le jeu
Exécuter la commande suivante :
bash
python tic_tac_toe.py

Règles du jeu
Le jeu commence avec une grille vide de 3 × 3.
Le joueur 1 utilise le symbole X.
Le joueur 2 utilise le symbole O.
Chaque joueur choisit une case en entrant un numéro entre 1 et 9.
Une case déjà occupée ne peut pas être sélectionnée.
Le premier joueur qui aligne trois symboles identiques gagne.
Si toutes les cases sont occupées sans qu'il y ait de gagnant, la partie se termine par une égalité.
Exemple de grille

1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9


Structure du projet

Tic-Tac-Toe/
│
├── tic_tac_toe.py
│
└── README.md


Améliorations possibles
Pour les prochaines versions, nous pourrions ajouter :

La possibilité de recommencer une partie sans relancer le programme.
Une gestion des erreurs lorsque l'utilisateur entre autre chose qu'un nombre.
Un compteur de victoires pour chaque joueur.
Une interface graphique.
Licence

Projet réalisé dans un cadre d'apprentissage et de découverte de la programmation Python.

:))
