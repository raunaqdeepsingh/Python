import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    n1 = float(input("Enter the first number: "))
    continue_calc = True

    while continue_calc:
        for symbol in operations:
            print(symbol)

        operation = input("Enter the mathematical operation: ")
        while operation not in operations:
            print("Inalid operation")
            operation = input("Enter the mathematical operation: ")

        n2 = float(input("Enter the second number: "))

        result = operations[operation](n1, n2)
        print(f"{n1} {operation} {n2} = {result}")

        choice = input(f"Do you wish the to continue with the result: {result} (yes/no): ")
        if choice.lower() == "yes":
            n1 = result
        else:
            continue_calc = False
            clear()
            calculator()

calculator()