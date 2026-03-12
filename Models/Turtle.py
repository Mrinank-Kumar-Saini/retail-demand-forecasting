## Create a polygon using turtle graphics

import turtle
piggy = turtle.Turtle()
def polygon(l,n):
    for i in range(n):
        piggy.forward(l)
        piggy.left(360/n)
        for i in range(3):
            piggy.forward(l)
            piggy.left(120)
polygon(100,5)
turtle.done()           