# Получаю barebuxa от пользователя
barebux = int(input("Vvedite barebuxa: "))

# Списщк чисел которые делятся на 5
bober = [i for i in range(1, barebux + 1) if i % 5 == 0]

print(f"Chisla ot 1 to {barebux}, kotorie delyatsya na 5:")
print(bober)