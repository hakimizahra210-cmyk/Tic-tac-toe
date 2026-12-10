#Projet Tic Tac toe
"""

Description : premier projet ensemble
Auteurs : zahra, Parastoo
Date : 2026.11.26

Version : 0.1.0
"""

print("Bienvenue au jeu")

def display_grid(Grille):
    print(Grille[0], "|", Grille[1], "|", Grille[2])
    print("---------")
    print(Grille[3], "|", Grille[4], "|", Grille[5])
    print("---------")
    print(Grille[6], "|", Grille[7], "|", Grille[8])

 #ask for a valid positionn
def demande_position():

    position= input("choose a case: ")

    position=position.rstrip()
    position=position.lstrip()

    if position.isdigit():
        position=int(position)
        if position>=1 and position<=9:
            return position
    print("Please enter a number between 1 and 9")
    return None        

# ADDED: Function to check the winner
def check_winner(Grille):
    combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in combinations:
        if Grille[a] == Grille[b] == Grille[c]:
            if Grille[a] == "X" or Grille[a] == "O":
                return Grille[a]

    return None


def play_ground():
    Grille = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

    joueur_courant = 0
    is_complete = False

    while is_complete == False:
        display_grid(Grille)

        player=demande_position()
        if player==None:
            continue
        position = player - 1


        # ADDED: Check if the case is already occupied
        if Grille[position] == "X" or Grille[position] == "O":
            print("This case is already occupied!")
            continue

        if (joueur_courant % 2) == 0:
            Grille[position] = "X"

        else:
            Grille[position] = "O"


        # ADDED: Check who is the winner
        winner = check_winner(Grille)


        if winner != None:
            display_grid(Grille)
            print(f"Player {winner} wins!")
            is_complete = True


        else:
            nombreasC = 0

            for i in range(len(Grille)):
                if Grille[i] == "X" or Grille[i] == "O":
                    nombreasC += 1

            is_complete = nombreasC == 9

            if is_complete:
                print("It's a draw!")


        joueur_courant += 1

play_ground()



