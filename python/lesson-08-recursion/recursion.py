def fibonacci_r(n):
    if n <=0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_r(n - 1) + fibonacci_r(n - 2)








def main():
    for i in range(10):
        print(fibonacci_r(i))


if __name__ == '__main__':
    main()