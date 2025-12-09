#Гаркин Вадим 
import random
#Создаём размеры матрицы (от 4 до 8)
height = random.randint(4, 8)
width = random.randint(4, 8)
# Исходный список значений
values = [-3, -5, -2, -12, 0, 15, 4, 7, 2]
# Создаём двумерную матрицу и заполняем случайными значениями из списка
matrix = []
for i in range(height):
    row = []
    for j in range(width):
        row.append(random.choice(values))
    matrix.append(row)
#Выводим матрицу в форматированном виде
print("Сгенерированная матрица:")
for row in matrix:
#Форматируем каждую строку: элементы через пробел, выравниваем по ширине
    formatted_row = " ".join(f"{num:3}" for num in row)
    print(formatted_row)
#Считаем сумму отрицательных элементов
negative_sum = 0
for row in matrix:
    for element in row:
        if element < 0:
            negative_sum += element

#Выводим сумму отрицательных элементов
print(f"\nСумма всех отрицательных элементов: {negative_sum}")
