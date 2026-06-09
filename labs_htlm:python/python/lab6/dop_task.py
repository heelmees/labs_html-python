'''number = int(input("Введите число: "))
sum_of_divisors = sum(i for i in range(1, number) if number % i == 0)

if sum_of_divisors == number:
    print(f"Число {number} является совершенным.")
else:
    print(f"Число {number} не является совершенным.")

input_number = input("Введите число: ")
insert_number = input("Введите число для вставки: ")
result = insert_number.join(input_number)
print(f"Результат: {result}") '''

number = input("Введите число: ")
max_digit = max(number)
result = ''.join(c + c if c == max_digit else c for c in number)
print(f"Результат: {result}")