#Projet Tic Tac toe
"""

Description : premier projet ensemble
Auteurs : Hakimi zahra , Parastoo
Date : 2026.11.26

Version : 0.1.0
"""
from queue import Full

print("Bienvenue au jeu")

def display_grid(Grille):
    print(Grille[0], "|", Grille[1], "|", Grille[2])
    print("---------")
    print(Grille[3], "|", Grille[4], "|", Grille[5])
    print("---------")
    print(Grille[6], "|", Grille[7], "|", Grille[8])

def play_ground():
    Grille = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

    is_complete = False
    while is_complete == False:
        display_grid(Grille)
        player1 = int(input("Choose one case player 1: "))
        position = player1 - 1
        Grille[position] = "X"
        display_grid(Grille)

        player2 = int(input("Choose one case player 2: "))
        position = player2 -1
        Grille[position] = "O"
        display_grid(Grille)
        nombreasC = 0
        for i in range(len(Grille)):
            if Grille[i] == "X" or Grille[i] == "O":
                nombreasC += 1
                print(nombreasC)
            print(i)
        is_complete = nombreasC == 9





play_ground()



