import random
chat = []
memory = []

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

def rpg():
    option = ["камень", "ножницы", "бумага"]
    print("Играем в 'Камень, ножницы, бумага'!")
    print("Напиши: камень, ножницы или бумага. Напиши 'стоп' для выхода.")

    while True:
        user = input("ты:").lower()
        if user not in option:
            print("Неверный ввод! Пиши только камень, ножницы или бумага.")
            continue

        bot = random.choice(option)
        print("БОТ:",bot)
        if user == bot:
            print("Ничья!")
        elif (user == "камень" and bot == "ножницы") or \
                (user == "ножницы" and bot == "бумага") or \
                (user == "бумага" and bot == "камень"):
            print("Ты победил! 🎉")
        else:
            print("Ты проиграл! 😢")




while True:
    command = input("напиши менью:")
    chat.append(command)
    if command == "угадай":
        guess_number()
    elif command == "каминь":
        rpg()
    elif command == "менью":
        print("=" * 25)
        print("MENU")
        print("=" * 25)
        print("-","угадай")
        print("-", "камень")
        print("-","менью")
        print("-", "история")
        print("-", "очистка")
        print("-", "запомни")
        print("-", "выход")
    elif command == "история":
        print("история:",chat)
    elif command == "очистка":
        chat.clear()
    elif command.startswith("запомни "):
        phrase = command[len("запомни "):]
        memory.append(phrase)
        print("Я запомнил:", phrase)
    elif command == "что ты запомнил":
        if memory:
            print("Я запомнил:")
            for phrase in memory:
                print("-", phrase)
        else:
            print("Я пока ничего не запомнил.")
    elif command == "выход":
        print("BYE")
        break
    else:
        print("такой комманды нету")