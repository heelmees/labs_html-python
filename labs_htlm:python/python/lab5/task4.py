import random
while True:
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    total = dice1 + dice2
    print(f"Первая кость: {dice1}")
    print(f"Вторая кость: {dice2}")
    print(f"Общая сумма: {total}")
    if input("Хотите повторить? (да/нет): ").strip().lower() != 'да':
        break