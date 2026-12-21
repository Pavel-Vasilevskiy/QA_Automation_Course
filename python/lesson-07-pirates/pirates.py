def pirates_and_coins():
    step = 1
    total_coins = int(input("Total coins: "))

    captain_piece = total_coins // 2
    pirates_coins = 0
    pirates_count = 0

    while pirates_coins + step <= captain_piece:
        pirates_coins += step
        pirates_count += 1

        print(
            f"Пірат отримує {step} монет.\n"
            f"Залишилось для піратів {captain_piece - pirates_coins} монет\n"
            f"Кількість піратів: {pirates_count}\n"
            f"****************"
        )

        step += 1

    print(f"Капітан отримує {captain_piece} монет")
    print(f"Кількість піратів + капітан: {pirates_count + 1}")

    return pirates_count + 1


result = pirates_and_coins()
print("Finish")