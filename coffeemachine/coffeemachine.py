
WATER_PER_CUP_ML = 200
MILK_PER_CUP_ML = 50
COFFEE_BEANS_PER_CUP_GRAMS = 15


def calculate_max_cups(available_water_ml, available_milk_ml, available_coffee_beans_grams):
    water_cups = available_water_ml // WATER_PER_CUP_ML
    milk_cups = available_milk_ml // MILK_PER_CUP_ML
    coffee_beans_cups = available_coffee_beans_grams // COFFEE_BEANS_PER_CUP_GRAMS

    return min(water_cups, milk_cups, coffee_beans_cups)


def main():
    available_water_ml = int(input("Write how many ml of water the coffee machine has:\n"))
    available_milk_ml = int(input("Write how many ml of milk the coffee machine has:\n"))
    available_coffee_beans_grams = int(input("Write how many grams of coffee beans the coffee machine has:\n"))
    number_of_cups = int(input("Write how many cups of coffee you will need:\n"))

    maximum_possible_cups = calculate_max_cups(
        available_water_ml,
        available_milk_ml,
        available_coffee_beans_grams
    )

    if maximum_possible_cups < number_of_cups:
        print(f"No, I can make only {maximum_possible_cups} cups of coffee")
    elif maximum_possible_cups > number_of_cups:
        additional_cups = maximum_possible_cups - number_of_cups
        print(f"Yes, I can make that amount of coffee (and even {additional_cups} more than that)")
    else:
        print("Yes, I can make that amount of coffee")


if __name__ == "__main__":
    main()
