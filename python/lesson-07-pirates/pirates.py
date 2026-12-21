def pirates_and_coins():
    next_payment = 1
    total_coins = int(input("Total coins: "))

    captain_piece = total_coins // 2
    pirates_budget = captain_piece
    pirates_coins = 0
    pirates_count = 0


    while pirates_coins + next_payment <= pirates_budget:
        pirates_coins += next_payment
        pirates_count += 1

        print(
            f"Пірат отримує {next_payment} монет.\n"
            f"Залишилось для піратів {pirates_budget - pirates_coins} монет\n"
            f"Кількість піратів: {pirates_count}\n"
            f"****************"
        )

        next_payment += 1

    extra_coins = pirates_budget - pirates_coins
    print(f"Капітан отримує {captain_piece} монет")
    print(f"Кількість піратів + капітан: {pirates_count + 1}")
    print(f"Залишок монет {extra_coins}")

    return pirates_count + 1


pirates_and_coins()

print("Finish")
