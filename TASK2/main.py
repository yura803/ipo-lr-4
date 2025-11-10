sheidak = int(input("vvedite maks znachenie ")) # запрашиваю макс значение списка
list = range(1,sheidak) # задаю значения изначального списка
tuff = [i*i for i in range(1,sheidak)] # создаю список со значениями в квадрате
print("spisok so znacheniyami ", tuff) # вывожу получившийся список
