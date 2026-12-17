import time
import random
from colorsys import rgb_to_hls, rgb_to_hsv
from re import fullmatch
from turtle import Turtle, Screen

timmy_the_turtle = Turtle()
timmy_the_turtle.shape('turtle')
timmy_the_turtle.speed(1000)
timmy_the_turtle.color("dark orchid")
Screen().setup(width=1.0, height=1.0,)
Screen().bgcolor("ivory")
def random_color():
    return "#{:06x}".format(random.randint(0,0xFFFFFF))
timmy_the_turtle.pensize(10)


def main():

    # for i in range(1,100):
    x = -960
    y = 520
    while True:
        if x >= 960:
            x = -960
            y -= 50
            print("New Line")
            print(f"X = {x}")
            print(f"Y = {y}")
        else:
            print(f"X = {x}")
            print(f"Y = {y}")
            timmy_the_turtle.penup()
            timmy_the_turtle.goto(x, y)
            timmy_the_turtle.pendown()
            timmy_the_turtle.color(random_color())
            timmy_the_turtle.dot()
            x += 50
            print(Screen().window_width())

if __name__ == "__main__":
    main()

screen = Screen()
Screen().window_width()

screen.exitonclick()