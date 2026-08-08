print("------------------------------------")
print("-----Higher Lower Game--------------")
print("------------------------------------")

from game_data import data
import random


game = True


a_option = random.choice(data)
b_option = random.choice(data)
score = 0


while game:

    a_count = a_option['follower_count']
    b_count = b_option['follower_count']
    print()
    print(f"\tCompare A: {a_option['name']}, a {a_option['description']}, from {a_option['country']}.")

    print('\tVS')

    print(f"\tAgainst B: {b_option['name']}, a {b_option['description']}, from {b_option['country']}.")
    print()

    user_answer = input("Who has more followers? Type 'A' or 'B':\t").lower()
    print("\n" * 20)

    if (user_answer == 'a') and (a_count > b_count):
        score += 1
        print(f"You are right! Current score {score}")
        a_option = b_option
        b_option = random.choice(data)

    elif (user_answer == 'b') and (b_count > a_count):
        score += 1
        print(f"You are right! Current score {score}")
        a_option = b_option
        b_option = random.choice(data)

    else:
        print(f"Sorry, that's wrong. Final score: {score}")
        game = False