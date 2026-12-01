
INITIAL_MACHINE_RESOURCES = {
    "water_ml": 400,
    "milk_ml": 540,
    "coffee_beans_grams": 120,
    "disposable_cups": 9,
    "money": 550
}

COFFEE_RECIPES = {
    1: {
        "name": "espresso",
        "water_ml": 250,
        "milk_ml": 0,
        "coffee_beans_grams": 16,
        "disposable_cups": 1,
        "price": 4
    },
    2: {
        "name": "latte",
        "water_ml": 350,
        "milk_ml": 75,
        "coffee_beans_grams": 20,
        "disposable_cups": 1,
        "price": 7
    },
    3: {
        "name": "cappuccino",
        "water_ml": 200,
        "milk_ml": 100,
        "coffee_beans_grams": 12,
        "disposable_cups": 1,
        "price": 6
    }
}


def display_machine_resources(resources):
    print("\nThe coffee machine has:")
    print(f"{resources['water_ml']} of water")
    print(f"{resources['milk_ml']} of milk")
    print(f"{resources['coffee_beans_grams']} of coffee beans")
    print(f"{resources['disposable_cups']} of disposable cups")
    print(f"{resources['money']} of money")


def buy_coffee(resources):
    coffee_choice = input(
        "What do you want to buy? 1 - espresso, 2 - latte, "
        "3 - cappuccino, back – to main menu:\n"
    ).strip().lower()

    if coffee_choice == "back":
        return

    if not coffee_choice.isdigit() or int(coffee_choice) not in COFFEE_RECIPES:
        print("Invalid coffee choice")
        return

    selected_recipe = COFFEE_RECIPES[int(coffee_choice)]

    required_resources = {
        "water_ml": "water",
        "milk_ml": "milk",
        "coffee_beans_grams": "coffee beans",
        "disposable_cups": "disposable cups"
    }

    for resource_name, display_name in required_resources.items():
        if resources[resource_name] < selected_recipe[resource_name]:
            print(f"Sorry, not enough {display_name}!")
            return

    print("I have enough resources, making you a coffee!")

    for resource_name in required_resources:
        resources[resource_name] -= selected_recipe[resource_name]

    resources["money"] += selected_recipe["price"]


def fill_machine(resources):
    water_to_add = int(
        input("Write how many ml of water do you want to add:\n")
    )
    milk_to_add = int(
        input("Write how many ml of milk do you want to add:\n")
    )
    coffee_beans_to_add = int(
        input("Write how many grams of coffee beans do you want to add:\n")
    )
    cups_to_add = int(
        input("Write how many disposable cups of coffee do you want to add:\n")
    )

    resources["water_ml"] += water_to_add
    resources["milk_ml"] += milk_to_add
    resources["coffee_beans_grams"] += coffee_beans_to_add
    resources["disposable_cups"] += cups_to_add


def take_money(resources):
    collected_money = resources["money"]
    print(f"I gave you {collected_money}")
    resources["money"] = 0


def main():
    machine_resources = INITIAL_MACHINE_RESOURCES.copy()

    while True:
        action = input(
            "\nWrite action (buy, fill, take, remaining, exit):\n"
        ).strip().lower()

        if action == "buy":
            buy_coffee(machine_resources)

        elif action == "fill":
            fill_machine(machine_resources)

        elif action == "take":
            take_money(machine_resources)

        elif action == "remaining":
            display_machine_resources(machine_resources)

        elif action == "exit":
            break

        else:
            print("Invalid action")


if __name__ == "__main__":
    main()
