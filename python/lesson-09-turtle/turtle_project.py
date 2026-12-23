import random
from turtle import Turtle, Screen


def random_color():
    return "#{:06x}".format(random.randint(0, 0xFFFFFF))


def main():
    screen = Screen()
    screen.update()
    screen.setup(width=1.0, height=1.0)
    screen.bgcolor("ivory")
    screen.tracer(0)

    screen_width = screen.window_width()
    screen_height = screen.window_height()

    timmy_the_turtle = Turtle()
    timmy_the_turtle.shape("turtle")
    timmy_the_turtle.speed(0)
    timmy_the_turtle.penup()

    step = 50
    margin = 20

    min_x = -screen_width // 2 + margin
    max_x = screen_width // 2 - margin
    max_y = screen_height // 2 - margin
    min_y = -screen_height // 2 + margin
    x = min_x
    y = max_y

    for y in range(max_y, min_y - 1, -step):
        for x in range(min_x, max_x + 1, step):
            timmy_the_turtle.goto(x, y)
            timmy_the_turtle.color(random_color())
            timmy_the_turtle.dot(10)

    screen.update()
    timmy_the_turtle.hideturtle()
    screen.exitonclick()


if __name__ == "__main__":
    main()
