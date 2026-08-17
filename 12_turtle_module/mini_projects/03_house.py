import turtle

screen = turtle.Screen()
screen.setup(width=600, height=400)

tim = turtle.Turtle()
tim.speed(1)



for i in range(2):
    tim.fd(200)
    tim.rt(90)
    tim.fd(100)
    tim.rt(90)


tim.rt(-45)
tim.fd(50)
tim.rt(45)
tim.fd(130)
tim.rt(45)
tim.fd(50)
tim.penup()

tim.goto(x=30, y=-100)

tim.pendown()
tim.rt(-45)
tim.rt(-90)
tim.fd(50)
tim.rt(90)
tim.fd(35)
tim.rt(90)
tim.fd(50)
tim.penup()

tim.goto(x=100, y=-50)

tim.pendown()
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.penup()

tim.goto(x=130, y=-50)

tim.pendown()
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.penup()

tim.goto(x=160, y=-50)

tim.pendown()
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.rt(-90)
tim.fd(20)
tim.penup()


screen.exitonclick()