from menu_data import resources, MENU

drinks = ['espresso', 'latte', 'cappuccino']

def off():
    print('End program')


def report():
    print("Current resource values:")
    for k, v in resources.items():
        if k != 'money':
            print(f"{k}: {v['quantity']}{v['unit']}")
        else:
            print(f"{k}: {v['unit']}{v['quantity']}")


def drink(user_input):
    user_request = MENU[user_input]
    print(user_request)

    ingredients = []

    extract_ingredients = user_request['ingredients']
    for k,v in extract_ingredients.items():
        ingredients.append(k)

    print(extract_ingredients)

    for i in ingredients:
        if resources[i]['quantity'] > extract_ingredients[i]:
            print('enough resources')
        else:
            print("Not enough resources")
        

    



start_coffe_machine = True

while start_coffe_machine:

    user_input = input("What would you like?\t").lower()

    if user_input == 'report':
        report()
        start_coffe_machine = False
    elif user_input == 'off':
        off()
        start_coffe_machine = False
    elif user_input in drinks:
        drink(user_input)
        start_coffe_machine = False