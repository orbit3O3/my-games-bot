import random

def guess_number():
    number = random.randint(1, 100)
    print("=" * 25)
    print("Я загадал число от 1 до 100. Угадай!")
    print("=" * 25)
    while True:
        user = input("Твой ответ: ")
        if not user.isdigit():
            print("Введи именно число!")
            continue

        user = int(user)

        if user < number:
            print("Больше")
        elif user > number:
            print("Меньше")
        else:
            print("Угадал!")
            break

def guess_word():
    word = ["кот", "арбуз", "робот", "книга", "луна"]
    botch = random.choice(word)
    print("=" * 25)
    print("Я загадал слова из этих\n кот", "арбуз", "робот", "книга", "луна")
    print("=" * 25)
    while True:
        user = input("Твой ответ: ")
        if user == botch:
            print("угадал")
        else:
            print("не угадал")


while True:
    command = input("\nНапиши команду (угадай / угадай 2 / помощь / выход): ").lower()

    if command == "угадай":
        guess_number()
    elif command == "угадай 2":
        guess_word()
    elif command == "помощь":
        print("-" * 10)
        print("Меню команд:")
        print("Угадай   — Угадай число")
        print("Угадай   — Угадай слова")
        print("помощь — Показать команды")
        print("выход  — Завершить")
        print("-" * 10)
    elif command == "выход":
        print("Пока!")
        break
    else:
        print("Неизвестная команда. Напиши 'помощь'.")