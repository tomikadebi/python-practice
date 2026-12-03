
import turtle as t

t.speed(3)
t.pensize(2)

# Move without drawing
def move(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()

# Draw a rectangle
def rectangle(width, height, color):
    t.setheading(0)
    t.fillcolor(color)
    t.begin_fill()

    for i in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)

    t.end_fill()

# House wall
move(-100, -100)
rectangle(200, 150, "gold")

# Roof
move(-100, 50)
t.fillcolor("red")
t.begin_fill()
t.goto(0, 150)
t.goto(100, 50)
t.goto(-100, 50)
t.end_fill()

# Door
move(-20, -100)
rectangle(40, 70, "brown")

# Left window
move(-80, -20)
rectangle(40, 40, "skyblue")

# Right window
move(40, -20)
rectangle(40, 40, "skyblue")

t.hideturtle()
t.done()
