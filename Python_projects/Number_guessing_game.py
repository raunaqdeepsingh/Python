import random
import time

def game():
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number between 1 and 100. ")

    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
    attempts = 0

    if difficulty == "easy":
        attempts = 10
    
    elif difficulty == "hard":
        attempts = 5

    elif difficulty == "exit":
        return
    
    else:
        print("Invalod option. Game restarting.")
        time.sleep(4)
        game()

    number = random.randint(1, 100)

    for i in range(attempts):
        print(f"You have {attempts-i} attempts remaining. ")
        guess = int(input("Make a guess: "))

        if guess == number:
            print(f"You win the number was {number}")
            break

        elif guess > number:
            print("Too high.")

        elif guess < number:
            print("Too low.")


game()