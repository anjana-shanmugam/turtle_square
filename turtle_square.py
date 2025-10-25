import turtle
turtle.Screen().bgcolor("magenta")
turtle.Screen().setup(300,400)
square= turtle.Turtle()
sides=4
length=100
angle=360.0/sides
for i in range(sides):
    square.forward(length)
    square.right(angle)
turtle.done()