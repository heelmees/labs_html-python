import random
while True:
    moods = {
        "Очень счастливо": ":D",
        "Счастливо": ":)",
        "Нейтрально": ":|",
        "Грустно": ":(",
        "Очень грустно": ":,("
    }

    current_mood = random.choice(list(moods.keys()))
    print(f"Ваше текущее настроение: {current_mood} {moods[current_mood]}")
    if input("Хотите повторить? (да/нет): ").strip().lower() != 'да':
        break