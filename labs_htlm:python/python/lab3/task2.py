# Программа "What is My Age in Seconds"
# Версия: 1.0
# Разработчик: Третьяков Р.А.
# Номер группы: 2БИ-2
# Дата разработки: 10.06.2026

from datetime import datetime

def calculate_age_in_seconds(birth_date):
    current_date = datetime.now()
    age = current_date - birth_date
    age_in_seconds = age.total_seconds()
    return age_in_seconds

def main():
    birth_date_str = input("Введите вашу дату рождения (ДД-ММ-ГГГГ): ")
    birth_date = datetime.strptime(birth_date_str, "%d-%m-%Y")
    age_in_seconds = calculate_age_in_seconds(birth_date)
    print(f"Ваш возраст в секундах: {int(age_in_seconds)}")

if __name__ == "__main__":
    main()