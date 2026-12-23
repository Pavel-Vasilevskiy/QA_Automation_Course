from turtle import Turtle, Screen


def main():
    pavlo_the_turtle = Turtle()
    pavlo_the_turtle.speed(0)
    pavlo_the_turtle.color("blue")
    screen = Screen()
    screen.setup(height=1.0, width=1.0)

    for i in range(50):
        for _ in range(4):
            pavlo_the_turtle.forward(300 + i)
            pavlo_the_turtle.left(90 + i)

    screen.exitonclick()


if __name__ == '__main__':
    main()
