import turtle as t
import random

is_race_on = False

screen = t.Screen()
screen.setup(height=400, width=500)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'black', 'brown']
all_turtles = []


x_coor = -230
y_coor = -100


for color in colors:
    new_turtle = t.Turtle(shape='turtle')
    new_turtle.color(color)
    new_turtle.penup()
    new_turtle.goto(x=x_coor, y=y_coor)
    y_coor += 30
    all_turtles.append(new_turtle)


if user_bet:
    is_race_on=True

while is_race_on:

    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print("You won")
            else:
                print("You lost")


        random_distance = random.randint(0,10)
        turtle.forward(random_distance)
    


screen.exitonclick()