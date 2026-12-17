def pirates_and_coins():
    a = int(input("The start coin amount: "))
    m = int(input("Total coins: "))
    captain_piece = int(m // 2)
    n = 0

    is_enough = True

    while is_enough:
        if m - a >= 0:
            m -= a
            n += 1
            print(f"Пірат отримує {a} монет.\nЗалишилось монет {m} з {captain_piece*2} монет\nКількість Піратів {n}\n\n****************")
            a += 1
        elif m - a <= 0:
            print(f"залишок монет {m}")
            is_enough = False


    n +=1 #+1 за капітана коли кількість монет досягла половини.
    print(f"Капітан отримує {captain_piece} монет")
    print(f"Кількість піратів + капітан: {n}")
    return n


result = pirates_and_coins()

print("Finish")