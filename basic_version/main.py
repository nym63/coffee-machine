# ---------------------------- MENU & RESOURCES ------------------------------- #

MENU = {
    'espresso': {
        'ingredients': {
            'water': 50,
            'coffee': 18,
        },
        'cost': 1.5,
    },
    'latte': {
        'ingredients': {
            'water': 200,
            'milk': 150,
            'coffee': 24,
        },
        'cost': 2.5,
    },
    'cappuccino': {
        'ingredients': {
            'water': 250,
            'milk': 100,
            'coffee': 24,
        },
        'cost': 3.0,
    }
}

resources = {
    'water': 300,
    'milk': 200,
    'coffee': 100,
}


# ---------------------------- CHECK RESOURCES ------------------------------- #
def compare_res(drink_option, resources_list):
    """Check if there are enough ingredients to make the drink.
    Returns True if enough, False otherwise.
    """
    ingredients = MENU[drink_option]['ingredients']

    for item, amount in ingredients.items():
        if amount > resources_list.get(item, 0):
            print(f'Sorry, there is not enough {item}.')
            return False
    return True


# ---------------------------- UPDATE RESOURCES ------------------------------- #
def update_resources(drink_option, resources_list):
    """Deduct used ingredients from resources and return updated resources + drink cost."""
    ingredients = MENU[drink_option]['ingredients']
    new_res = resources_list.copy()

    for item, amount in ingredients.items():
        new_res[item] -= amount

    return new_res, MENU[drink_option]['cost']


# ---------------------------- PRINT REPORT ------------------------------- #
def print_resources(resources_list, av_money):
    """Print current resource levels and money collected."""
    print(
        f"Water: {resources_list['water']}ml\n"
        f"Milk: {resources_list['milk']}ml\n"
        f"Coffee: {resources_list['coffee']}g\n"
        f"Money: ${av_money:.2f}"
    )


# ---------------------------- COIN PROCESSING ------------------------------- #
def insert_coins(drink_option):
    """Ask user to insert coins and return the amount accepted by the machine."""
    print('Please insert your coins:')
    try:
        n_quart = int(input('Quarters: '))
        n_dimes = int(input('Dimes: '))
        n_nick = int(input('Nickles: '))
        n_penn = int(input('Pennies: '))
    except ValueError:
        print('Invalid input. Transaction canceled.')
        return 0

    ins_total = n_quart*0.25 + n_dimes*0.10 + n_nick*0.05 + n_penn*0.01
    cost = MENU[drink_option]['cost']

    if ins_total < cost:
        print('Insufficient funds. Money refunded.')
        return 0
    elif ins_total > cost:
        change = round(ins_total - cost, 2)
        print(f"Here's ${change} in change.")
        return cost
    else:
        return cost


# ---------------------------- MAIN PROGRAM ------------------------------- #
def coffee_machine():
    """Main loop for the Coffee Machine."""
    global resources
    total = 0
    option = ''

    print("Welcome to the best cafe in town!\nHere's our menu:")
    while option != 'off':
        print("""
        +----------------MENU----------------+
        | Item            Price       Option |
        +------------------------------------+
        | Espresso........$1.50........'E'   |
        | Latte...........$2.50........'L'   |
        | Cappuccino......$3.00........'C'   |
        +------------------------------------+
        """)
        option = input(
            "To continue, choose an item from the menu using the Option column "
            "(E/L/C), type 'R' \nfor an up to date list of available resources, "
            "or 'OFF' to shut down: "
        ).lower()

        drink = None
        if option == 'r':
            print_resources(resources, total)
        elif option == 'e':
            drink = 'espresso'
        elif option == 'l':
            drink = 'latte'
        elif option == 'c':
            drink = 'cappuccino'
        elif option != 'off':
            print('Invalid option, try again.')

        if drink:
            if compare_res(drink, resources):
                reg = insert_coins(drink)
                if reg > 0: # Only make drink if payment succeeds
                    resources, earned = update_resources(drink, resources)
                    total += earned
                    print(f'Here is your {drink} ☕. Enjoy!')


# Run the coffee machine
coffee_machine()