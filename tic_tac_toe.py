# Tic-Tac-Toe Game with Simple AI
# Developed using Python

import random

# Create an empty game board
board = [" " for i in range(9)]

# Display the game board
def display_board():

    print("\n")

    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))

        if i < 6:
            print("---+---+---")

    print("\n")


# Check whether a player has won
def check_winner(player):

    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:

        if board[a] == board[b] == board[c] == player:
            return True

    return False


# Check whether the board is full
def check_draw():

    return " " not in board


# Computer AI decision-making
def computer_move():

    # Rule 1: Check whether computer can win
    for i in range(9):

        if board[i] == " ":

            board[i] = "O"

            if check_winner("O"):
                return

            board[i] = " "

    # Rule 2: Block the user's winning move
    for i in range(9):

        if board[i] == " ":

            board[i] = "X"

            if check_winner("X"):
                board[i] = "O"
                return

            board[i] = " "

    # Rule 3: Choose the center if available
    if board[4] == " ":
        board[4] = "O"
        return

    # Rule 4: Choose a random available position
    available_positions = [
        i for i in range(9) if board[i] == " "
    ]

    if available_positions:

        position = random.choice(available_positions)
        board[position] = "O"


# Main game function
def play_game():

    print("==============================")
    print("     TIC-TAC-TOE WITH AI      ")
    print("==============================")

    print("You are X")
    print("Computer is O")

    print("\nPosition numbers:")
    print(" 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9")

    while True:

        display_board()

        # Get user move
        try:
            position = int(input("Enter your position (1-9): ")) - 1

        except ValueError:
            print("Please enter a valid number!")
            continue

        # Validate user input
        if position < 0 or position > 8:
            print("Choose a position between 1 and 9!")
            continue

        if board[position] != " ":
            print("This position is already occupied!")
            continue

        # Place user's X
        board[position] = "X"

        # Check user win
        if check_winner("X"):

            display_board()
            print("Congratulations! You won!")
            break

        # Check draw
        if check_draw():

            display_board()
            print("The game is a draw!")
            break

        # Computer's turn
        print("\nComputer is thinking...")
        computer_move()

        display_board()

        # Check computer win
        if check_winner("O"):

            print("Computer wins! Better luck next time!")
            break

        # Check draw
        if check_draw():

            print("The game is a draw!")
            break


# Start the game
if __name__ == "__main__":
    play_game()