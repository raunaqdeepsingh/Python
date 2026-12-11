#FUNCTIONS

def my_fun():
    result = 3*2
    return result


def format_name(f_name, l_name):
     """It is going to take a first and last name and format it
     to return the title case version of the name."""
     
     if f_name == "" or l_name == "":
          return "You did not provide valid inputs"
     result = f_name + " " + l_name
     return result.title()

print(format_name(input("What's your first name? :"), input("What's your last name? :")))


