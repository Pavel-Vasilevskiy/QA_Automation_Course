
def fibonacci_r(n):
    if n <=0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_r(n - 1) + fibonacci_r(n - 2)






def main():
    for i in range(50):
        print(fibonacci_r(i))
    # count_out(4)

if __name__ == '__main__':
    main()