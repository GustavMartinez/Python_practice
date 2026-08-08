# BLACKJACK GAME

import random

cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]


def keep_playing():

    user_cards = []
    computer_cards = []


    for _ in range(2):

        generate_user_cards = random.choice(cards)
        user_cards.append(generate_user_cards)
        generate_computer_cards = random.choice(cards)
        computer_cards.append(generate_computer_cards)


    user_score = sum(user_cards)
    computer_score = sum(computer_cards)


    while computer_score < 17:
        generate_computer_cards = random.choice(cards)
        computer_cards.append(generate_computer_cards)
        computer_score += generate_computer_cards

        if (computer_score > 21) and (11 in computer_cards):
            computer_cards.remove(11)
            computer_cards.append(1)
            computer_score = sum(computer_cards)

    game_on = True

    while game_on:

        if user_score < 21:
            print(f"\tYour cards: {user_cards}, current score: {user_score}")
            print(f"\tComputer's first card: {computer_cards[0]}") 

            user_new_card = input("Type 'y' to get another card, type 'n' to pass:\t")

            if user_new_card == 'y':
                generate_user_cards = random.choice(cards)
                user_cards.append(generate_user_cards)
                user_score+=generate_user_cards

                if (user_score > 21) and (11 in user_cards):
                    user_cards.remove(11)
                    user_cards.append(1)
                    user_score = sum(user_cards)


            elif user_new_card == 'n':
                game_on = False
                print(f"\tYour final hand: {user_cards}, final score {user_score}")
                print(f"\tcomputer's final hand: {computer_cards}, final score {computer_score}")
                if computer_score > 21:
                    print("Opponent went over. you win")
                elif user_score > computer_score:
                    print("User wins")
                elif user_score < computer_score:
                    print(f"Computer wins")
                elif user_score == computer_score:
                    print("Draw")

        elif user_score > 21:
            print(f"Your final hand: {user_cards}, current score {user_score}")
            # print(f"computer's final hand: {computer_cards}, final score: {computer_score}")
            print(f"You went over. You lose")
            game_on = False

        elif user_score == 21:
            print(f"Your final hand: {user_cards}, current score {user_score}")
            print("Blackjack! User Wins")
            game_on = False

        else:
            game_on = False



game = True

while game:
    new_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': \t")

    if new_game == 'n':
        game = False

    elif new_game == 'y':
        keep_playing()

    else:
        print("Not a valid command, try again")

