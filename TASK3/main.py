# Запрашиваю число от пользователя
nigg = int(input("Введите число для проверки: "))
if nigg > 1:
    # Начинаю проверку с числа 2
    virgin = 2
    gidroshklyapka = True
    
    # Проверяю числа до квадратного корня из числа
    while virgin * virgin <= nigg:
        if nigg % virgin == 0:
            gidroshklyapka = False
            break
        virgin += 1
    
    # Вывожу результат
    if gidroshklyapka:
        print(f"{nigg} - простое число")
    else:
        print(f"{nigg} - составное число")
else:
    print(f"{nigg} - не является простым числом")