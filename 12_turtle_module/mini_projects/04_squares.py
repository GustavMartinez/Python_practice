import turtle

tim = turtle.Turtle()
screen = turtle.Screen()

tim.speed(1)
tim.penup()
tim.goto(y=200, x=-200)
tim.pendown()

x_coor = tim.xcor()
y_coor = tim.ycor()
distancia = 400
angulo = 90

while distancia > 0:
    
    tim.pendown()
    tim.fd(distancia)
    tim.rt(angulo)
    tim.fd(distancia)
    tim.rt(angulo)
    tim.fd(distancia)
    tim.rt(angulo)
    tim.fd(distancia)
    tim.rt(angulo)
    x_coor += 20
    y_coor -= 20
    distancia -= 40
    tim.penup()
    tim.goto(y=y_coor, x=x_coor)
    









screen.exitonclick()