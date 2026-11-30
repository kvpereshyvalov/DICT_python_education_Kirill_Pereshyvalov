
FIRST_PLAYER_NAME = "John"
SECOND_PLAYER_NAME = "Jack"


def main():
    pencil_count = int(input("How many pencils would you like to use:\n"))

    first_player_name = input(
        f"Who will be the first ({FIRST_PLAYER_NAME}, {SECOND_PLAYER_NAME}):\n"
    )

    if first_player_name == FIRST_PLAYER_NAME:
        current_player_name = FIRST_PLAYER_NAME
        next_player_name = SECOND_PLAYER_NAME
    else:
        current_player_name = SECOND_PLAYER_NAME
        next_player_name = FIRST_PLAYER_NAME

    print("|" * pencil_count)

    while pencil_count > 0:
        print(f"{current_player_name}'s turn:")
        pencils_taken = int(input())

        pencil_count -= pencils_taken

        if pencil_count == 0:
            break

        print("|" * pencil_count)

        current_player_name, next_player_name = (
            next_player_name,
            current_player_name
        )


if __name__ == "__main__":
    main()


