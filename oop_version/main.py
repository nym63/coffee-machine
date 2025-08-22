from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine


def main():
    coffee_machine = CoffeeMaker()
    cash_register = MoneyMachine()
    menu = Menu()

    is_off = False

    while not is_off:
        # Show menu
        print(f"Welcome to the best cafe in town! On today's menu, we have: {menu.get_items()}.")

        option = input(
            "To continue, choose a drink from the menu, type 'R' for an up to date list"
            " of available resources, \nor 'OFF' to shut down: "
        ).lower()

        if option == 'r':
            # Print machine status
            coffee_machine.report()
            cash_register.report()

        elif option == 'off':
            is_off = True

        else:
            # Try to find the drink
            drink_choice = menu.find_drink(option)
            if drink_choice:
                # Check resources
                if coffee_machine.is_resource_sufficient(drink_choice):
                    print(f'The drink costs ${drink_choice.cost:.2f}.')
                    # Process payment
                    if cash_register.make_payment(drink_choice.cost):
                        coffee_machine.make_coffee(drink_choice)


if __name__ == "__main__":
    main()
