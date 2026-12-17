import turtle
import random

t = turtle.Turtle()
t.speed(0)  # Fastest speed

for _ in range(50):
    t.penup()
    t.goto(random.randint(-200, 200), random.randint(-200, 200))
    t.pendown()
    t.dot(random.randint(5, 20), (random.random(), random.random(), random.random()))  # Random size and color

turtle.done()