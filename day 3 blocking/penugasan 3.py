import turtle

t = turtle.Turtle()
t.speed(3)

# Bagian Merah
t.color("red")
t.begin_fill()
for i in range(2):
    t.forward(200)
    t.right(90)
    t.forward(100)
    t.right(90)
t.end_fill()

# Bagian Putih
t.penup()
t.goto(0, -100)
t.pendown()
t.color("white")
t.begin_fill()
for i in range(2):
    t.forward(200)
    t.right(90)
    t.forward(100)
    t.right(90)
t.end_fill()

turtle.done()N