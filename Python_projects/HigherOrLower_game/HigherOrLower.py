import random
from HigherOrLower_Data import data
import os

def end_game(game_score):
        clear()
        print(f"Sorry thats wrong, final score = {game_score}")

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def game():

    print(r"""

     _   _ _       _                
    | | | (_)     | |               
    | |_| |_  __ _| |__   ___ _ __  
    |  _  | |/ _` | '_ \ / _ \ '__| 
    | | | | | (_| | | | |  __/ |    
    \_| |_/_|\__, |_| |_|\___|_|    
              __/ |                 
             |___/                  
     _                              
    | |                             
    | |     _____      _____ _ __   
    | |    / _ \ \ /\ / / _ \ '__|  
    | |___| (_) \ V  V /  __/ |     
    \_____/\___/ \_/\_/ \___|_|     
                                
                                 
""")

    game_score = 0

    random_person_1 = random.choice(data)
    random_person_2 = random.choice(data)

    print(f"Compare A: {random_person_1['name']}, a {random_person_1['description']}, from {random_person_1['country']}")
    print('\n')
    print(f"Against B: {random_person_2['name']}, a {random_person_2['description']}, from {random_person_2['country']}")

    choice =  input("Who has more followers 'A' or 'B': ")

    if choice == 'A':
        if random_person_1['follower_count'] > random_person_2['follower_count']:
            game_score += 1
        else:
            end_game(game_score)
            return

    elif choice == 'B':
        if random_person_2['follower_count'] > random_person_1['follower_count']:
            game_score += 1
        else:
            end_game(game_score)
            return

    else:
        end_game(game_score)
        return

    continue_game = True

    while continue_game:

        clear()
        print(r"""

    _   _ _       _                
    | | | (_)     | |               
    | |_| |_  __ _| |__   ___ _ __  
    |  _  | |/ _` | '_ \ / _ \ '__| 
    | | | | | (_| | | | |  __/ |    
    \_| |_/_|\__, |_| |_|\___|_|    
            __/ |                 
            |___/                  
    _                              
    | |                             
    | |     _____      _____ _ __   
    | |    / _ \ \ /\ / / _ \ '__|  
    | |___| (_) \ V  V /  __/ |     
    \_____/\___/ \_/\_/ \___|_|     
                            
                                
    """)
        
        print(f"Current score: {game_score}")

        random_person_1 = random_person_2
        random_person_2 = random.choice(data)

        print(f"Compare A: {random_person_1['name']}, a {random_person_1['description']}, from {random_person_1['country']}")
        print('\n')
        print(f"Against B: {random_person_2['name']}, a {random_person_2['description']}, from {random_person_2['country']}")

        choice =  input("Who has more followers 'A' or 'B': ")

        if choice == 'A':
            if random_person_1['follower_count'] > random_person_2['follower_count']:
                game_score += 1
                continue
            else:
                end_game(game_score)
                break

        elif choice == 'B':
            if random_person_2['follower_count'] > random_person_1['follower_count']:
                game_score += 1
                continue

            else:
                end_game(game_score)
                break

        else:
            end_game(game_score)
            break



game()