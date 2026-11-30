
FIRST_PLAYER_NAME = "John"
SECOND_PLAYER_NAME = "Jack"

MIN_PENCILS_PER_TURN = 1
MAX_PENCILS_PER_TURN = 3


def main():
    while True:
        pencil_input = input("How many pencils would you like to use:\n")

        if not pencil_input.isdigit():
            print("The number of pencils should be numeric")
            continue

        pencil_count = int(pencil_input)

        if pencil_count <= 0:
            print("The number of pencils should be positive")
            continue

        break

    while True:
        first_player_name = input(
            f"Who will be the first ({FIRST_PLAYER_NAME}, {SECOND_PLAYER_NAME}):\n"
        )

        if first_player_name not in (FIRST_PLAYER_NAME, SECOND_PLAYER_NAME):
            print(
                f"Choose between '{FIRST_PLAYER_NAME}' and '{SECOND_PLAYER_NAME}'"
            )
            continue

        break

    if first_player_name == FIRST_PLAYER_NAME:
        current_player_name = FIRST_PLAYER_NAME
        next_player_name = SECOND_PLAYER_NAME
    else:
        current_player_name = SECOND_PLAYER_NAME
        next_player_name = FIRST_PLAYER_NAME

    print("|" * pencil_count)

    while pencil_count > 0:
        print(f"{current_player_name}'s turn!")

        while True:
            pencils_input = input()

            if pencils_input not in ("1", "2", "3"):
                print("Possible values: '1', '2' or '3'")
                continue

            pencils_taken = int(pencils_input)

            if pencils_taken > pencil_count:
                print("Too many pencils were taken")
                continue

            break

        pencil_count -= pencils_taken

        if pencil_count == 0:
            print(f"{next_player_name} won!")
            break

        print("|" * pencil_count)

        current_player_name, next_player_name = (
            next_player_name,
            current_player_name
        )


if __name__ == "__main__":
    main()


