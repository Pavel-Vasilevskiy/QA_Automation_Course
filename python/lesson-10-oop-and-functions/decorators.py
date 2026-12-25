
def select(input_func):
    def wrapper():
        print("**************************")
        input_func()
        print("**************************")
    return wrapper

@select
def hello():
    print("Hello World")

hello()

