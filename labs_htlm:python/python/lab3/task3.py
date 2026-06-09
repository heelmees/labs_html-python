# Программа для ATM, выдающего запрашиваемую сумму оптимальным способом
# Вариант: 1
# Версия: 1.0
# Разработчик: Третьяков Р.А.
# Номер группы: 2БИ-2
# Дата разработки: 10.06.2026

def calculate_denominations(amount_euros, amount_cents):
    banknotes = [500, 200, 100, 50, 20, 10, 5]
    coins = [2, 1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01]
    result = {'Банкноты': {}, 'Монеты': {}}

    for note in banknotes:
        if amount_euros >= note:
            result['Банкноты'][note] = amount_euros // note
            amount_euros %= note

    total_cents = amount_euros * 100 + amount_cents

    for coin in coins:
        coin_value = int(coin * 100)
        if total_cents >= coin_value:
            result['Монеты'][coin] = total_cents // coin_value
            total_cents %= coin_value

    return result

def main():
    euros = int(input("Введите количество евро: "))
    cents = int(input("Введите количество центов: "))
    
    denominations = calculate_denominations(euros, cents)
    
    print("Банкнотами:")
    for note, count in denominations['Банкноты'].items():
        print(f"{note} евро: {count}")
    
    print("Монетами:")
    for coin, count in denominations['Монеты'].items():
        print(f"{coin:.2f} евро: {count}")

if __name__ == "__main__":
    main()