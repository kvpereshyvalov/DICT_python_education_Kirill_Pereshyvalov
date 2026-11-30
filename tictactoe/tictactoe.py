EMPTY_CELL = "_"
PLAYER_X = "X"
PLAYER_O = "O"

WINNING_COMBINATIONS = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)]
]


def print_game_board(game_board):
    print("---------")

    for row in game_board:
        display_row = "".join(
            " " if cell == EMPTY_CELL else cell
            for cell in row
        )
        print("| " + display_row + " |")

    print("---------")


def has_winner(game_board, player_symbol):
    for combination in WINNING_COMBINATIONS:
        if all(
            game_board[row][column] == player_symbol
            for row, column in combination
        ):
            return True

    return False


def get_game_state(game_board):
    x_count = sum(row.count(PLAYER_X) for row in game_board)
    o_count = sum(row.count(PLAYER_O) for row in game_board)

    x_wins = has_winner(game_board, PLAYER_X)
    o_wins = has_winner(game_board, PLAYER_O)

    if abs(x_count - o_count) > 1 or (x_wins and o_wins):
        return "Impossible"

    if x_wins:
        return "X wins"

    if o_wins:
        return "O wins"

    if any(EMPTY_CELL in row for row in game_board):
        return "Game not finished"

    return "Draw"


def make_player_move(game_board):
    while True:
        try:
            row_number, column_number = map(
                int,
                input("Enter the coordinates: ").split()
            )
        except ValueError:
            print("You should enter numbers!")
            continue

        if not (1 <= row_number <= 3 and 1 <= column_number <= 3):
            print("Coordinates should be from 1 to 3!")
            continue

        if game_board[row_number - 1][column_number - 1] != EMPTY_CELL:
            print("This cell is occupied! Choose another one!")
            continue

        game_board[row_number - 1][column_number - 1] = PLAYER_X
        break


def main():
    cells = input("Enter cells: ")

    game_board = [
        list(cells[0:3]),
        list(cells[3:6]),
        list(cells[6:9])
    ]

    print_game_board(game_board)

    make_player_move(game_board)

    print_game_board(game_board)


if __name__ == "__main__":
    main()