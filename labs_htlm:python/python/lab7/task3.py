def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def specific_element(n):
    return fibonacci(n)

def elements_up_to_n(n):
    return [fibonacci(i) for i in range(n + 1)]

def elements_up_to_limit(limit):
    i = 0
    result = []
    while True:
        fib = fibonacci(i)
        if fib > limit:
            break
        result.append(fib)
        i += 1
    return result

while True:
    print("1) Вывод конкретного элемента последовательности")
    print("2) Вывод всех элементов до указанного элемента")
    print("3) Вывод части последовательности до указанного значения")
    choice = input("Выберите опцию (1, 2, 3) или 'exit' для выхода: ")

    if choice == '1':
        n = int(input("Введите номер элемента последовательности: "))
        print(f"{n}-й элемент: {specific_element(n)}")
    elif choice == '2':
        n = int(input("Введите номер: "))
        print(f"Элементы до {n}-го: {elements_up_to_n(n)}")
    elif choice == '3':
        limit = int(input("Введите значение предела: "))
        print(f"Элементы до значения {limit}: {elements_up_to_limit(limit)}")
    elif choice == 'exit':
        break
    else:
        print("Неправильный выбор. Попробуйте снова.")