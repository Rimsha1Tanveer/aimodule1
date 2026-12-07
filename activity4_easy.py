import random
from colorama import Fore, Style, init

init(autoreset=True)

def show_board(board):
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")
    print()


def check_win(board, symbol):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for win in wins:
        if all(board[i] == symbol for i in win):
            return True

    return False


def player_move(board, symbol):
    while True:
        try:
            move = int(input("Enter a number (1-9): "))

            if move < 1 or move > 9:
                print("Choose a number from 1 to 9.")
            elif board[move - 1] in ["X", "O"]:
                print("That place is already taken.")
            else:
                board[move - 1] = symbol
                break

        except ValueError:
            print("Please enter a number.")


def ai_move(board, symbol):
    empty = []

    for i in range(9):
        if board[i] not in ["X", "O"]:
            empty.append(i)

    move = random.choice(empty)
    board[move] = symbol


def game():
    print(Fore.GREEN + "Welcome to Tic-Tac-Toe!")

    name = input("Enter your name: ")

    while True:
        board = ["1", "2", "3",
                 "4", "5", "6",
                 "7", "8", "9"]

        choice = input("Do you want X or O? ").upper()

        if choice == "X":
            player = "X"
            ai = "O"
        else:
            player = "O"
            ai = "X"

        while True:
            show_board(board)

            # Player's turn
            player_move(board, player)

            if check_win(board, player):
                show_board(board)
                print(Fore.GREEN + name + " won!")
                break

            if all(x in ["X", "O"] for x in board):
                show_board(board)
                print("It's a tie!")
                break

            # AI's turn
            ai_move(board, ai)

            if check_win(board, ai):
                show_board(board)
                print(Fore.RED + "AI won!")
                break

        again = input("Play again? (yes/no): ").lower()

        if again != "yes":
            print("Thanks for playing!")
            break


game()
