from lzma import LZMAFile

from pirates import result


def sum (a,b):
    return a+b
def multiply(a,b):
    return a*b
def subtract(a, b):
    return a-b

def select_operation(choise):
    if choise == 1:
        return sum
    elif choise ==2:
        return subtract
    else:
        return multiply


operation = select_operation(1)