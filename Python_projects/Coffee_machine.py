# makes 3 hot coffees

# coin operated 

# Program requirements - print report, check if resources are enough
# process coins, check transaction successful, make the coffe and deduct the resources

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def stop_machine():
    global keep_running 
    keep_running = False


def coffee_machine():
    coffee = input("What would you like? (espresso/latte/cappuccino): ")
    if coffee in ["espresso", "latte", "cappuccino"]:
        process_coins(coffee)

    elif coffee == "report":
        print_report()

    elif coffee == "stop":
        stop_machine()

    else:
        print("Wrong selection. ")

def process_coins(coffee):
    print("Please insert coins. ")
    quarters = int(input("How many quarters? : "))
    dimes = int(input("How many dimes? : "))
    nickels = int(input("How many dimes? : "))
    pennies = int(input("How many pennies? : "))

    money_collected = (quarters*0.25) + (dimes*0.10) + (nickels*0.05) + (pennies*0.01)
    balance = 0

    if money_collected >= MENU[coffee]["cost"]:
        balance = money_collected - MENU[coffee]["cost"]
        if resources["water"] >= MENU[coffee]["ingredients"]["water"]:
            if resources["coffee"] >= MENU[coffee]["ingredients"]["coffee"]:
                resources["water"] -= MENU[coffee]["ingredients"]["water"]
                resources["coffee"] -= MENU[coffee]["ingredients"]["coffee"]
                if coffee == "espresso":
                    pass
                else:

                    if resources["milk"] >= MENU[coffee]["ingredients"]["milk"]:
                        resources["milk"] -= MENU[coffee]["ingredients"]["milk"]

                    else:
                        print("Sorry we don't have enough ingredients")
                        return
            else:
                print("Sorry we don't have enough ingredients")
                return
        else:
            print("Sorry we don't have enough ingredients")
            return

        print(f"Here is ${balance} in change.")
        print(f"Enjoy your {coffee}")

    else:
        print("Sorry thats not enough money. Money refunded.")


def print_report():
    print(f"Water: {resources["water"]} \nCoffee: {resources["coffee"]} \nMilk: {resources['milk']}")


keep_running = True

while keep_running:
    coffee_machine()