while True:
    amount = float(input("Введите сумму для размена: "))
    coins = [2, 1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01]
    result = {}
    total_cents = int(amount * 100)
    for coin in coins:
        coin_value = int(coin * 100)
        if total_cents >= coin_value:
            result[coin] = total_cents // coin_value
            total_cents %= coin_value
    print("Размен:")
    for coin, count in result.items():
        print(f"{coin:.2f} евро: {count}")
    if input("Хотите повторить? (да/нет): ").strip().lower() != 'да':
        break