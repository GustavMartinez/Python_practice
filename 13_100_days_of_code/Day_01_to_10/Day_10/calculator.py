def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}


print("Calculator")


def calculator():

    should_accumulate = True
    num_1 = float(input("What is the first number:\t"))

    while should_accumulate:

        for i in operations:
            print(i)

        operation = input("Pick an operation:\t")

        num_2 = float(input("What is the next number?:\t"))

        result = operations[operation](num_1, num_2)

        print(f"{num_1} {operation} {num_2} = {result}")

        choice = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation:\t")


        if choice == "y":
            num_1 = result
        else:
            should_accumulate = False
            print("\n" * 20)
            calculator()

            
calculator()

    