#Scope

x = 1

def increase_x():
    x = 2
    print(f"x inside the function: {x}")

increase_x()
print(f"x outside the function: {x}")
