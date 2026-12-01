
WATER_PER_CUP_ML = 200
MILK_PER_CUP_ML = 50
COFFEE_BEANS_PER_CUP_GRAMS = 15


def main():
    number_of_cups = int(input("Write how many cups of coffee you will need:\n"))

    required_water_ml = number_of_cups * WATER_PER_CUP_ML
    required_milk_ml = number_of_cups * MILK_PER_CUP_ML
    required_coffee_beans_grams = number_of_cups * COFFEE_BEANS_PER_CUP_GRAMS

    print(f"For {number_of_cups} cups of coffee you will need:")
    print(f"{required_water_ml} ml of water")
    print(f"{required_milk_ml} ml of milk")
    print(f"{required_coffee_beans_grams} g of coffee beans")


if __name__ == "__main__":
    main()
