# Программа "Try to Guess the Number"
# Версия: 1.0
# Разработчик: Третьяков Р.А.
# Группа: 2БИ-2
# Дата разработки: 10.06.2026

import random

print("Добро пожаловать в игру 'Попробуй угадать число'!")

while True:
    min_val = int(input("Введите минимальное значение диапазона: "))
    max_val = int(input("Введите максимальное значение диапазона: "))
    max_attempts = int(input("Введите максимальное количество попыток: "))

    secret_number = random.randint(min_val, max_val)
    attempts = 0
    guessed = False

    while attempts < max_attempts and not guessed:
        guess = int(input(f"Угадайте число ({min_val}-{max_val}): "))
        attempts += 1

        if guess < secret_number:
            print("Загаданное число больше.")
        elif guess > secret_number:
            print("Загаданное число меньше.")
        else:
            guessed = True
            print(f"Поздравляем! Вы угадали число {secret_number} за {attempts} попыток.")

    if not guessed:
        print("Game Over! Вы исчерпали все попытки.")

    retry = input("Хотите сыграть еще раз? (да/нет): ").strip().lower()
    if retry != 'да':
        break

print("Спасибо за игру!")