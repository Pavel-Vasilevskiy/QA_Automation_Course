from turtle import Turtle, Screen

pavlo_the_turtle = Turtle()
Screen().setup(height=1.0,width=1.0)

def main():
    screen = Screen()
    screen.exitonclick()
    while True:

        pavlo_the_turtle.forward(300)
        pavlo_the_turtle.backward(300)

if __name__ == '__main__':
    main()


