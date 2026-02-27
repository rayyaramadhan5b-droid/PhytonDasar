import turtle

t = turtle.Turtle()
t.speed(3)

# Persegi Panjang
def persegi_panjang(panjang, lebar):
    for i in range(2):
        t.forward(panjang)
        t.right(90)
        t.forward(lebar)
        t.right(90)

# Segitiga
def segitiga(sisi):
    for i in range(3):
        t.forward(sisi)
        t.left(120)

# Trapesium
def trapesium(atas, bawah, tinggi):
    t.forward(bawah)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(atas)
    t.left(60)
    t.forward(tinggi)
    t.left(120)

# Jajar Genjang
def jajar_genjang(panjang, tinggi):
    t.forward(panjang)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.forward(panjang)
    t.left(60)
    t.forward(tinggi)
    t.left(120)

# Belah Ketupat
def belah_ketupat(sisi):
    for i in range(2):
        t.forward(sisi)
        t.left(60)
        t.forward(sisi)
        t.left(120)

# Menampilkan
t.penup()
t.goto(-250, 100)
t.pendown()
persegi_panjang(100, 60)

t.penup()
t.goto(-50, 100)
t.pendown()
segitiga(100)

t.penup()
t.goto(100, 100)
t.pendown()
trapesium(80, 120, 70)

t.penup()
t.goto(-150, -100)
t.pendown()
jajar_genjang(100, 60)

t.penup()
t.goto(100, -100)
t.pendown()
belah_ketupat(80)

turtle.done()