def print_game_board(game_board):
    print("---------")

    for row in game_board:
        print("| " + " ".join(row) + " |")

    print("---------")


def main():
    cells = input("Enter cells: ")

    game_board = [
        list(cells[0:3]),
        list(cells[3:6]),
        list(cells[6:9])
    ]

    print_game_board(game_board)


if __name__ == "__main__":
    main()

