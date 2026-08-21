import turtle

tim = turtle.Turtle()
screen = turtle.Screen()

distance = 500


tim.penup()
tim.goto(x=-250, y=250)
tim.pendown()

for i in range(3):
    tim.fd(distance)
    tim.rt(90)

while distance > 0:
    distance-=10
    for i in range(2):
        tim.fd(distance)
        tim.rt(90)



screen.exitonclick()
