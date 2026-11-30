
FIRST_PLAYER_NAME = "John"
SECOND_PLAYER_NAME = "Jack"


def main():
    pencil_count = int(input("How many pencils would you like to use:\n"))

    first_player_name = input(
        f"Who will be the first ({FIRST_PLAYER_NAME}, {SECOND_PLAYER_NAME}):\n"
    )

    print("|" * pencil_count)
    print(f"{first_player_name} is going first!")


if __name__ == "__main__":
    main()


