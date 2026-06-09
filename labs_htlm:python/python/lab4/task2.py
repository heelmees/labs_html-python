# Программа эмуляции игры "Dice" (игра в кости)
# Версия: 1.0
# Разработчик: Третьяков Р.А.
# Группа: 2БИ-2
# Дата разработки: 10.06.2026

import random
dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

total = dice1 + dice2

print(f"Первая кость: {dice1}")
print(f"Вторая кость: {dice2}")
print(f"Общая сумма: {total}")