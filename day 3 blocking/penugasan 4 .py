import turtle

t = turtle.Turtle()
t.left(90)
t.speed(0)

def fibonacci_tree(panjang, n):
    if n == 0:
        return
    t.forward(panjang)
    t.left(30)
    fibonacci_tree(panjang * 0.7, n-1)
    t.right(60)
    fibonacci_tree(panjang * 0.7, n-1)
    t.left(30)
    t.backward(panjang)

t.penup()
t.goto(0, -200)
t.pendown()

fibonacci_tree(80, 6)

turtle.done()