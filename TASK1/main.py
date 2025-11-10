GOAT = int(input("vvedite chislo do chetnogo ")) # запрашиваю число
sybau = 1 # ввожу переменную которую буду выводить
print(f"chetnie chisla do chisla {GOAT}:") 
while sybau < GOAT: # ввожу цикл для i которая должна быть меньше n
    if (sybau % 2 == 0): # ввожу оператор ветвления if если остаток от деления i на 2 равен 0
        print(sybau) # вывожу значения i
    sybau+=1 # делаю инкремент i до выполнения условия
