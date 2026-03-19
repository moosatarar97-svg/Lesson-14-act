import turtle

turtle.Screen().bgcolor("black")

turtle.Screen().setup(300,400)

polygon=turtle.Turtle()

polygon.pencolor("yellow")

polygon.fillcolor("yellow")

polygon.begin_fill()

sides=6

length=70

angle=360/sides

for i in range (sides):
    polygon.forward(length)
    polygon.right(angle)

polygon.end_fill()

turtle.done()