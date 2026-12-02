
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


class CoffeeMachine:
    STATE_MAIN_MENU = "main_menu"
    STATE_BUY = "buy"
    STATE_FILL_WATER = "fill_water"
    STATE_FILL_MILK = "fill_milk"
    STATE_FILL_COFFEE_BEANS = "fill_coffee_beans"
    STATE_FILL_CUPS = "fill_cups"
    STATE_OFF = "off"

    FILL_STEPS = {
        STATE_FILL_WATER: ("water_ml", STATE_FILL_MILK),
        STATE_FILL_MILK: ("milk_ml", STATE_FILL_COFFEE_BEANS),
        STATE_FILL_COFFEE_BEANS: ("coffee_beans_grams", STATE_FILL_CUPS),
        STATE_FILL_CUPS: ("disposable_cups", STATE_MAIN_MENU)
    }

    def __init__(self):
        self.resources = INITIAL_MACHINE_RESOURCES.copy()
        self.current_state = self.STATE_MAIN_MENU

    @property
    def is_running(self):
        return self.current_state != self.STATE_OFF

    def get_prompt(self):
        prompts = {
            self.STATE_MAIN_MENU:
                "Write action (buy, fill, take, remaining, exit):",
            self.STATE_BUY:
                "What do you want to buy? 1 - espresso, 2 - latte, "
                "3 - cappuccino, back – to main menu:",
            self.STATE_FILL_WATER:
                "Write how many ml of water do you want to add:",
            self.STATE_FILL_MILK:
                "Write how many ml of milk do you want to add:",
            self.STATE_FILL_COFFEE_BEANS:
                "Write how many grams of coffee beans do you want to add:",
            self.STATE_FILL_CUPS:
                "Write how many disposable cups of coffee you want to add:"
        }

        return prompts.get(self.current_state, "")

    def process_input(self, user_input):
        user_input = user_input.strip().lower()

        if self.current_state == self.STATE_MAIN_MENU:
            self._process_main_menu(user_input)

        elif self.current_state == self.STATE_BUY:
            self._process_buy_input(user_input)

        elif self.current_state in self.FILL_STEPS:
            self._process_fill_input(user_input)

    def _process_main_menu(self, action):
        if action == "buy":
            self.current_state = self.STATE_BUY

        elif action == "fill":
            self.current_state = self.STATE_FILL_WATER

        elif action == "take":
            collected_money = self.resources["money"]
            print(f"I gave you {collected_money}")
            self.resources["money"] = 0

        elif action == "remaining":
            self.display_resources()

        elif action == "exit":
            self.current_state = self.STATE_OFF

        else:
            print("Invalid action")

    def _process_buy_input(self, user_input):
        if user_input == "back":
            self.current_state = self.STATE_MAIN_MENU
            return

        if not user_input.isdigit() or int(user_input) not in COFFEE_RECIPES:
            print("Invalid coffee choice")
            return

        selected_recipe = COFFEE_RECIPES[int(user_input)]

        required_resources = {
            "water_ml": "water",
            "milk_ml": "milk",
            "coffee_beans_grams": "coffee beans",
            "disposable_cups": "disposable cups"
        }

        for resource_name, display_name in required_resources.items():
            if self.resources[resource_name] < selected_recipe[resource_name]:
                print(f"Sorry, not enough {display_name}!")
                self.current_state = self.STATE_MAIN_MENU
                return

        print("I have enough resources, making you a coffee!")

        for resource_name in required_resources:
            self.resources[resource_name] -= selected_recipe[resource_name]

        self.resources["money"] += selected_recipe["price"]

        self.current_state = self.STATE_MAIN_MENU

    def _process_fill_input(self, user_input):
        if not user_input.isdigit():
            print("Please enter a non-negative integer.")
            return

        resource_amount = int(user_input)

        resource_name, next_state = self.FILL_STEPS[self.current_state]

        self.resources[resource_name] += resource_amount

        self.current_state = next_state

    def display_resources(self):
        print("\nThe coffee machine has:")
        print(f"{self.resources['water_ml']} of water")
        print(f"{self.resources['milk_ml']} of milk")
        print(f"{self.resources['coffee_beans_grams']} of coffee beans")
        print(f"{self.resources['disposable_cups']} of disposable cups")
        print(f"{self.resources['money']} of money")


def main():
    coffee_machine = CoffeeMachine()

    while coffee_machine.is_running:
        print(coffee_machine.get_prompt())
        user_input = input()
        coffee_machine.process_input(user_input)


if __name__ == "__main__":
    main()
