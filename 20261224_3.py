import turtle

turtle.setup(1000, 600)    
t = turtle.Turtle()
t.speed(100)

def square(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.goto(x + width, y)
    t.goto(x + width, y + height)
    t.goto(x, y + height)
    t.goto(x, y)
    t.end_fill()

def triangle(x, y, width, height, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.goto(x + width, y)
    t.goto(x + width / 2, y + height)
    t.goto(x, y)
    t.end_fill()

def cir(x, y, size, color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    t.circle(size)
    t.end_fill()

def house(x, y, wall, roof, window):
    square(x, y, 80, 95, wall)
    triangle(x, y + 95, 80, 75, roof)
    square(x + 18, y + 48, 44, 28, window)

def tree(x, y, color):
    square(x + 30, y, 40, 62, "sienna")
    triangle(x, y + 62, 100, 115, color)
    triangle(x + 8, y + 126, 84, 98, color)

def building(x, y, height, color):
    square(x, y, 80, height, color)

def car(x, y, color):
    square(x, y, 112, 38, color)
    square(x + 30, y + 38, 52, 24, color)
    cir(x + 28, y - 13, 13, "black")
    cir(x + 84, y - 13, 13, "black")

square(-470, -170, 940, 95, "lightgray")

building(-470, -67, 165, "steelblue")
building(160, -67, 202, "lightcoral")

house(-370, -67, "lightyellow", "tomato", "skyblue")
house(-154, -67, "mistyrose", "hotpink", "white")
house(-56, -67, "honeydew", "seagreen", "gold")
house(258, -67, "lavender", "royalblue", "lightyellow")

tree(-272, -67, "limegreen")
tree(42, -67, "darkorange")
tree(356, -67, "forestgreen")

car(-200, -145, "crimson")
car(220, -145, "gold")

t.hideturtle()  

turtle.done()
