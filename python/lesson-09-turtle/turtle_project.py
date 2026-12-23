
import random
from turtle import Turtle, Screen


screen = Screen()
screen.setup(width=1.0, height=1.0)
screen.bgcolor("ivory")

screen_width = screen.window_width()
screen_height = screen.window_height()


def random_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))


def main():
    timmy_the_turtle = Turtle()
    timmy_the_turtle.shape("turtle")
    timmy_the_turtle.speed(0)
    timmy_the_turtle.pensize(10)

    step = 50
    margin = 20

    min_x = -screen_width // 2 + margin
    max_x = screen_width // 2 - margin
    max_y = screen_height // 2 - margin
    min_y = -screen_height // 2 + margin

    x = min_x
    y = max_y

    while y >= min_y:
        if x > max_x:
            x = min_x
            y -= step
            continue

        timmy_the_turtle.penup()
        timmy_the_turtle.goto(x, y)
        timmy_the_turtle.pendown()
        timmy_the_turtle.color(random_color())
        timmy_the_turtle.dot(10)

        x += step

    screen.exitonclick()


if __name__ == "__main__":
    main()
