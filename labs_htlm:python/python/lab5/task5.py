import random
while True:
    surprises = [
        "шоколадная монета",
        "игрушка",
        "предсказание",
        "купон на скидку",
        "мелодия",
    ]

    chosen_surprise = random.choice(surprises)
    print("Вы получили пирожок с сюрпризом!")
    print(f"Ваш сюрприз: {chosen_surprise}")
    if input("Хотите повторить? (да/нет): ").strip().lower() != 'да':
        break