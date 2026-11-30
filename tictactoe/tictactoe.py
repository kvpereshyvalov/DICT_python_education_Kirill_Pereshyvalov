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
        print("| " + " ".join(row) + " |")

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


def main():
    cells = input("Enter cells: ")

    game_board = [
        list(cells[0:3]),
        list(cells[3:6]),
        list(cells[6:9])
    ]

    print_game_board(game_board)

    game_state = get_game_state(game_board)
    print(game_state)


if __name__ == "__main__":
    main()