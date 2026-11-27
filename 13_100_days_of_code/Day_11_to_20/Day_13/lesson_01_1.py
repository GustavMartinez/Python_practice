
try:
    age = int(input("number"))

except ValueError:
        print("You have typed an invalid number. Try again with a numerical response")
        age = int(input("number"))
