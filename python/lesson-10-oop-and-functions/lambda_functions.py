# Лямбда- вирази це анонімні функції. Вони невеликі
# lambda [параметри] : інструкція

message = lambda: print("Hello world")

message()

def outer():
    n=5
    def inner():
        nonlocal n
        n += 1
        print(n)
    return inner

fn = outer()
fn()
fn()
fn()