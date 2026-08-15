import turtle
import time

tim = turtle.Turtle('square')
screen = turtle.Screen()

square = True

vertices = 14

for i in range(vertices):
    tim.speed(1)
    tim.forward(100)
    tim.right(360/vertices)


screen.exitonclick()
