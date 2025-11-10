# Пользователь вводит числа через пробел
draingang = input("Vveditte chisla ")

# Преобразую строку в список чисел
numbers = [float(x) for x in draingang.split()]

# Вывожу сумму с помощью цикла for
total = 0
for number in numbers:
    total += number

print(f"Vash Spisok: {numbers}")
print(f"Summa chisel {total}")