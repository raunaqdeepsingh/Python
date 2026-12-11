import os
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def blackjack():
    begin = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")

    if begin == "y":
        my_random_card_1, my_random_card_2 = random.choice(cards), random.choice(cards)
        computer_random_card_1 = random.choice(cards)

        my_hand = [my_random_card_1, my_random_card_2]
        computer_hand = [computer_random_card_1]
        computer_final_hand = computer_hand

        computer_total = 0
        for card in computer_hand:
            computer_total += card
        while computer_total < 17:
            new_card = random.choice(cards)
            computer_final_hand.append(new_card)
            computer_total += new_card


        print(f"Your cards: [{my_hand[0]}, {my_hand[1]}], current score: {my_hand[0] + my_hand[1]}")
        print(f"Computer's first card: {computer_hand[0]}")

        next_card = input("Type 'y' to get another card, type 'n' to pass: ")
        if next_card == "y":
            continue_game = True

            while continue_game:
                my_random_card_next = random.choice(cards)
                my_hand.append(my_random_card_next)
                total = 0
                for card in my_hand:
                    total += card
                print(f"Your cards: {my_hand}, current score: {total}")
                print(f"Computer's first card: {computer_hand[0]}")

                if total > 21:
                    continue_game = False
                    print(f"Your final hand: {my_hand}, final score: {total}")
                    print(f"Computer's final hand: {computer_hand[0]}, final score: {computer_hand[0]}")
                    print("You went over. You lose.")

                elif total < 21:
                    next_card = input("Type 'y' to get another card, type 'n' to pass: ")
                    if next_card == "y":
                        continue
                    elif next_card == "n":
                        print(f"Your final hand: {my_hand}, final score: {total}")
                        print(f"Computer's final hand: {computer_final_hand}, final score: {computer_total}")
                        if computer_total > 21:
                            print("Opponent went over. You win.")
                            continue_game = False
                        elif computer_total > total:
                            print("Computer wins.")
                            continue_game = False
                        elif total > computer_total:
                            print("You win.")
                            continue_game = False

                    else:
                        next_card = input("Type 'y' to get another card, type 'n' to pass: ")

        elif next_card == "n":
            total = 0
            for card in my_hand:
                total += card
            print(f"Your final hand: {my_hand}, final score: {total}")
            print(f"Computer's final hand: {computer_final_hand}, final score: {computer_total}")
            if computer_total > 21:
                print("Opponent went over. You win.")
            elif computer_total > total:
                print("Computer wins.")
            elif total > computer_total:
                print("You win.")



blackjack()