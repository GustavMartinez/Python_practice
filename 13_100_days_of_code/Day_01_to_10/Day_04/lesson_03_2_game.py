import random

def game():
    toss = True

    while toss:

        random_number = random.randint(0,1)

        if random_number == 0:
            print("Heads")
        else:
            print("Tails")

        new_toss = input("new toss?")

        if new_toss == "n":
            toss = False

game()