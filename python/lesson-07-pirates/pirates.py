

def pirates_and_coins():
    a = int(input("The start coin amount: "))
    m = int(input("Total coins: "))
    count = int(m // 2)
    n = 0

    while m >= count:
        m -= a
        n += 1
        print(f"Пірат отримує {a} монет.\nЗалишилось монет {m} з {count*2} монет\nКількість Піратів {n}\n\n****************")
        a += 1
    n +=1 #+1 за капітана коли кількість монет досягла половини.
    print(f"Капітан отримує {m} монет")
    print(f"Кількість піратів + капітан: {n}")
    return n


result = pirates_and_coins()
# pirates_and_coins(starter,total_coins, counter)


print("Finish")