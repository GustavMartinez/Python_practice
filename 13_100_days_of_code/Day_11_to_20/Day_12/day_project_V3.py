import random


def game(attempts, number_to_guess):
    print(f"You have {attempts} attempts remaining to guess the number.")

    guessing = True
    user_guess = int(input("Make a guess: "))
    attempts_remaining = attempts

    while guessing:

        if attempts_remaining > 1:
            if user_guess != number_to_guess:
                if user_guess > number_to_guess:
                    print("Too high")
                else:
                    print("Too low")
                print("Guess again.")
                attempts_remaining -= 1
                print(f"You have {attempts_remaining} attempts remaining to guess the number.")
                user_guess = int(input("Make a guess: "))
            elif user_guess == number_to_guess:
                print(f"You got it! The answer was {number_to_guess}")
                guessing = False
        else:
            guessing = False
            print("You've run out of guesses. Refresh the page to run again")
            print(f"The number was: {number_to_guess}")


def play():
    print("I'm thinking of a number between 1 and 100.")

    number_to_guess = random.randint(1,100)

    # print(number_to_guess)


    difficulty = input("Choose a difficulty. Type 'easy' or 'hard':\t").lower()

    if difficulty == 'easy':
        game(10, number_to_guess)
    elif difficulty == 'hard':
        game(5, number_to_guess)


print("------------------------------------")
print("Welcome to the Number Guessing Game!")
print("------------------------------------")

play()