import turtle

star = turtle.Turtle()

star.speed(1)

vertices = 5

for i in range(vertices):
    star.fd(100)
    star.right((360/vertices)*2)



screen = turtle.Screen()



screen.exitonclick()