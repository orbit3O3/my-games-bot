import random

chat_history = []
memory = []

def guess_number():
    number = random.randint(1, 10)
    print("Я загадал число от 1 до 10. Попробуй угадать!")
    while True:
        guess = input("Твой ответ: ")
        if guess.lower() == "стоп":
            print("Выход из игры.")
            break
        if not guess.isdigit():
            print("Введи число.")
            continue
        if int(guess) == number:
            print("Угадал!")
            break
        else:
            print("Не угадал. Попробуй ещё.")

def rps():
    options = ['камень', 'ножницы', 'бумага']
    bot_choice = random.choice(options)
    user = input("Камень, ножницы или бумага? ").lower()
    if user not in options:
        print("Неверный выбор.")
        return
    print("Бот выбрал:", bot_choice)
    if user == bot_choice:
        print("Ничья!")
    elif (user == 'камень' and bot_choice == 'ножницы') or \
         (user == 'ножницы' and bot_choice == 'бумага') or \
         (user == 'бумага' and bot_choice == 'камень'):
        print("Ты победил!")
    else:
        print("Бот победил!")

while True:
    command = input("\nВведи команду (игра, камень, история, запомни, что ты запомнил, очисти, выход): ")
    chat_history.append(command)

    if command == "игра":
        guess_number()
    elif command == "камень":
        rps()
    elif command == "история":
        print("История чата:")
        for msg in chat_history:
            print("-", msg)
    elif command.startswith("запомни "):
        phrase = command[len("запомни "):]
        memory.append(phrase)
        print("Я запомнил:", phrase)
    elif command == "что ты запомнил":
        print("Я запомнил:")
        for item in memory:
            print("-", item)
    elif command == "очисти":
        memory.clear()
        print("Память очищена.")
    elif command == "выход":
        print("Пока!")
        break
    else:
        print("Неизвестная команда.")
