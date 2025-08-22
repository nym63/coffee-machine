class CoffeeMaker:
    """Models the coffee machine that manages resources and makes drinks."""

    def __init__(self):
        self.resources = {
            "water": 300,
            "milk": 200,
            "coffee": 100,
        }

    def report(self):
        """Prints a report of all resources."""
        print(f"Water: {self.resources['water']}ml")
        print(f"Milk: {self.resources['milk']}ml")
        print(f"Coffee: {self.resources['coffee']}g")

    def is_resource_sufficient(self, drink):
        """Checks if there are enough ingredients to make the drink.
        Returns True if the drink can be made, False otherwise.
        """
        for item, required in drink.ingredients.items():
            if required > self.resources.get(item, 0):
                print(f'Sorry, there is not enough {item}.')
                return False
        return True

    def make_coffee(self, order):
        """Deducts the required ingredients from the resources and serves the drink."""
        for item, amount in order.ingredients.items():
            self.resources[item] -= amount
        print(f'Here is your {order.name} ☕️. Enjoy!')
