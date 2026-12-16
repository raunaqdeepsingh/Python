#Scope

x = 1                               # GLOBAL SCOPE

def increase_x():
    x = 2                           # LOCAL SCOPE
    print(f"x inside the function: {x}")

increase_x()
print(f"x outside the function: {x}")


# If you create a variable within a function then it would only be accessible
# within that funtion. If it is written within an if block then it would be 
# accessible outside it as well.


# Modifying Global scope

y = 1

def increase_y():
    global y          # used to access element outside the local scope.
    y += 1 
    print(f"y after modifying it inside function: {y}")

increase_y


# Global constants - uppercase and seperated with underscores

PI = 3.14159

