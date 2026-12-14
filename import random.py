import random

print("Я загадал число от 1 до 10. У тебя 5 попыток, чтобы угадать.")

number = random.randint(1, 10)
i = 5

while i > 0:
    твое_число = int(input("Твой ответ: "))
    
    if твое_число == number:
        print("Заядлый игроман")
        break
    else:
        print("Лошара и лузер.")
        
    i = i - 1

if i == 0:
    print("Игра окончена! ТЫ ГЛАВНЫЙ ЛОШАРА РАЙОНА И ПЕТУХ Загаданное число было:", number)