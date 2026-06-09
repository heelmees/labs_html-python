import random

while True:
    euros = int(input("Введите количество евро: "))
    cents = int(input("Введите количество центов: "))
    banknotes = [500, 200, 100, 50, 20, 10, 5]
    coins = [2, 1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01]
    total_cents = euros * 100 + cents
    result = {'Банкноты': {}, 'Монеты': {}}
    for note in banknotes:
        note_value = note * 100
        if total_cents >= note_value:
            result['Банкноты'][note] = total_cents // note_value
            total_cents %= note_value
    for coin in coins:
        coin_value = int(coin * 100)
        if total_cents >= coin_value:
            result['Монеты'][coin] = total_cents // coin_value
            total_cents %= coin_value
    print("Выдача:")
    for note, count in result['Банкноты'].items():
        print(f"{note} евро: {count}")
    for coin, count in result['Монеты'].items():
        print(f"{coin:.2f} евро: {count}")
    if input("Хотите повторить? (да/нет): ").strip().lower() != 'да':
        break