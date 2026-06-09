''' number = int(input("Введите число: "))
digits = list(map(int, str(number)))
total_sum = sum(digits)
number_of_digits = len(digits)
print(f"Сумма цифр: {total_sum}, Количество цифр: {number_of_digits}") 

base = int(input("Введите число: "))
exponent = int(input("Введите степень: "))
result = base ** exponent
print(f"{base} в степени {exponent} равно: {result}")

number = int(input("Введите число: "))
unique_digits = set(str(number))
print(f"Количество различных цифр: {len(unique_digits)}")

number = int(input("Введите число: "))
max_digit = max(map(int, str(number)))
print(f"Наибольшая цифра: {max_digit}")

number = input("Введите число: ")
is_palindrome = number == number[::-1]
print(f"Число {number} является палиндромом: {is_palindrome}")

number = int(input("Введите число: "))
is_prime = True
if number < 2:
    is_prime = False
else:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break
print(f"Число {number} является простым: {is_prime}")

number = int(input("Введите число: "))
prime_divisors = []
for i in range(2, number + 1):
    while number % i == 0:
        prime_divisors.append(i)
        number //= i
print(f"Простые делители: {prime_divisors}")

def gcd(x, y):
    while y:
        x, y = y, x % y
    return x

def lcm(x, y):
    return x * y // gcd(x, y)

num1 = int(input("Введите первое число: "))
num2 = int(input("Введите второе число: "))
print(f"НОД: {gcd(num1, num2)}, НОК: {lcm(num1, num2)}")

from datetime import datetime, timedelta

day = int(input("Введите день: "))
month = int(input("Введите месяц: "))
year = int(input("Введите год: "))
current_date = datetime(year, month, day)
next_day = current_date + timedelta(days=1)
print(f"Дата следующего дня: {next_day.strftime('%d-%m-%Y')}") '''

n = int(input("Введите номер элемента последовательности: "))
a, b = 0, 1
for _ in range(n):
    a, b = b, a + b
print(f"{n}-й элемент последовательности Фибоначчи: {a}")