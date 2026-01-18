import turtle
import random
import time

# ---------------- PANTALLA ----------------
pantalla = turtle.Screen()
pantalla.setup(900, 700)
pantalla.bgcolor("#0b1d26")
pantalla.title("Árbol de Navidad con Nieve ❄️🎄")

# ---------------- TORTUGA ----------------
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

# ---------------- ESTRELLA ----------------
def estrella():
    t.goto(0, 260)
    t.setheading(0)
    t.color("gold")
    t.begin_fill()
    t.pendown()
    for _ in range(5):
        t.forward(45)
        t.right(144)
    t.end_fill()
    t.penup()

# ---------------- TRONCO ----------------
def tronco():
    t.goto(-35, -260)
    t.color("#8b5a2b")
    t.begin_fill()
    t.pendown()
    for _ in range(2):
        t.forward(70)
        t.left(90)
        t.forward(100)
        t.left(90)
    t.end_fill()
    t.penup()

# ---------------- CAPA DEL ARBOL ----------------
def capa(y, ancho, alto):
    t.goto(-ancho // 2, y)
    t.color("#0f7d40")
    t.begin_fill()
    t.pendown()
    t.forward(ancho)
    t.left(120)
    t.forward(alto)
    t.left(120)
    t.forward(alto)
    t.left(120)
    t.end_fill()
    t.penup()

# ---------------- ADORNOS ----------------
adornos_pos = []

def adornos():
    colores = ["red", "gold", "blue", "pink", "white"]
    for _ in range(45):
        x = random.randint(-140, 140)
        y = random.randint(-180, 200)
        adornos_pos.append((x, y))
        t.goto(x, y)
        t.dot(10, random.choice(colores))

# ---------------- LUCES ----------------
def luces():
    colores = ["red", "yellow", "blue", "white", "orange"]
    for x, y in adornos_pos:
        t.goto(x, y)
        t.dot(10, random.choice(colores))

# ---------------- NIEVE ----------------
nieve = []

def crear_nieve():
    for _ in range(120):
        x = random.randint(-450, 450)
        y = random.randint(-350, 350)
        nieve.append([x, y])

def animar_nieve():
    for copo in nieve:
        copo[1] -= random.randint(1, 4)
        if copo[1] < -350:
            copo[1] = 350
            copo[0] = random.randint(-450, 450)
        t.goto(copo[0], copo[1])
        t.dot(4, "white")

# ---------------- DIBUJO INICIAL ----------------
tronco()

capa(-80, 340, 220)
capa(-10, 270, 190)
capa(70, 200, 160)
capa(140, 130, 130)

estrella()
adornos()
crear_nieve()

# ---------------- ANIMACION ----------------
while True:
    luces()
    animar_nieve()
    time.sleep(0.3)
