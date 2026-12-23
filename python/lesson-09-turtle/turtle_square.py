from turtle import Turtle, Screen

pavlo_the_turtle = Turtle()
pavlo_the_turtle.speed(0)
pavlo_the_turtle.color("blue")
Screen().setup(height=1.0,width=1.0)
screen = Screen()

def main():

    for i in range(50):
        pavlo_the_turtle.forward(300+i)
        pavlo_the_turtle.left(90+i)
        pavlo_the_turtle.forward(300+i)
        pavlo_the_turtle.left(90+i)
        pavlo_the_turtle.forward(300+i)
        pavlo_the_turtle.left(90+i)
        pavlo_the_turtle.forward(300+i)
        pavlo_the_turtle.left(90 + i)

    screen.exitonclick()


if __name__ == '__main__':
    main()
