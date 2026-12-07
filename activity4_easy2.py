import random
from colorama import Fore, init

init(autoreset=True)

def show_board(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])


def win(board, symbol):
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for line in lines:
        if all(board[i] == symbol for i in line):
            return True

    return False


def player_move(board):
    while True:
        try:
            move = int(input("Choose a number (1-9): ")) - 1

            if move < 0 or move > 8:
                print("Choose 1 to 9.")
            elif board[move] in ["X", "O"]:
                print("That place is taken.")
            else:
                board[move] = "X"
                break

        except ValueError:
            print("Enter a number.")


def ai_move(board):
    empty = []

    for i in range(9):
        if board[i] not in ["X", "O"]:
            empty.append(i)

    move = random.choice(empty)
    board[move] = "O"


def game():
    print(Fore.GREEN + "Welcome to Tic-Tac-Toe!")

    board = ["1", "2", "3",
             "4", "5", "6",
             "7", "8", "9"]

    while True:
        show_board(board)

        player_move(board)

        if win(board, "X"):
            show_board(board)
            print(Fore.GREEN + "You won!")
            break

        if all(x in ["X", "O"] for x in board):
            print("It's a tie!")
            break

        ai_move(board)

        if win(board, "O"):
            show_board(board)
            print(Fore.RED + "AI won!")
            break


game()
