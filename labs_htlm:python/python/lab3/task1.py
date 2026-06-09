# Интерактивная программа работы с простыми типами данных
# Версия: 1.0
# Разработчик: Третьяков Р.А.
# Номер группы: 2БИ-2
# Дата разработки: 10.06.2026

def main():
    Chameleon1 = input("Введите ваше имя: ")
    Chameleon2 = int(input("Введите ваш почтовый индекс: "))
    print(f"Chameleon1: {Chameleon1}, тип: {type(Chameleon1)}")
    print(f"Chameleon2: {Chameleon2}, тип: {type(Chameleon2)}")

    Chameleon2_str = str(Chameleon2)
    birth_date = 10  # пример: 10
    result = Chameleon2_str * birth_date
    print(f"Результат преобразования и умножения: {result}")
    
    Chameleon3 = Chameleon1 + str(Chameleon2)
    print(f"Chameleon3: {Chameleon3}, тип: {type(Chameleon3)}")
    
    Chameleon3_list = list(Chameleon3)
    print(f"Chameleon3 как список: {Chameleon3_list}, тип: {type(Chameleon3_list)}")
    
    print(f"Первый элемент списка: {Chameleon3_list[0]}, последний элемент: {Chameleon3_list[-1]}")
    age = 25
    Chameleon3_list[0] = age
    print(f"Обновленный список: {Chameleon3_list}")
    
    user_list = input("Введите элементы списка через запятую: ").split(',')
    Chameleon3_list += user_list
    print(f"Список после добавления: {Chameleon3_list}")
    print(f"Список после умножения на 2: {Chameleon3_list * 2}")
    
    Chameleon3_tuple = tuple(Chameleon3_list)
    print(f"Chameleon3 как кортеж: {Chameleon3_tuple}, тип: {type(Chameleon3_tuple)}")
    
    try:
        Chameleon3_tuple[0] = 30
    except TypeError as e:
        print(f"Ошибка: {e}")
    
    another_tuple = ("новый",)
    combined_tuple = Chameleon3_tuple + another_tuple
    multiplied_tuple = Chameleon3_tuple * 2
    print(f"Сложение кортежей: {combined_tuple}")
    print(f"Умножение кортежа: {multiplied_tuple}")
    
    Chameleon3_set = set(Chameleon3_list)
    print(f"Chameleon3 как множество: {Chameleon3_set}, тип: {type(Chameleon3_set)}")
    print("Множества используются для хранения уникальных значений.")
    
    My_Dictionary = {
        "кот": "cat",
        "собака": "dog",
        "яблоко": "apple",
        "книга": "book",
        "стол": "table"
    }
    print(f"Перевод 'кот': {My_Dictionary['кот']}")
    print(f"Словарь: {My_Dictionary}")
    
    print("Python позволяет работать с различными типами данных легко и эффективно благодаря динамической типизации и универсальности команд.")

if __name__ == "__main__":
    main()