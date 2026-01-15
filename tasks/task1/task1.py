import math
import sys

def calculate_path(n, m):
    numbers = [i for i in range(1, n + 1)]
    intervals = []
    path = []
    current = 0
    while True:
        path.append(str(numbers[current]))
        interval = []
        for i in range(m):
            index = (current + i) % n 
            interval.append(str(numbers[index]))
        intervals.append(''.join(interval))
        last_index = (current + m - 1) % n
        if last_index == 0:
            break
        current = last_index
    return intervals, ''.join(path)

if len(sys.argv) != 5:
    print("Количество аргументов не соответствует требуемому: необходимо ввести 4 значения аргументов, по 2 значения на каждый из двух массивов")
    sys.exit(1)
try:
    n1, m1, n2, m2 = map(int, sys.argv[1:5])
except ValueError:
    print("Значения аргументов должны быть целыми числами")
    sys.exit(1)
print(f"Массив 1: n = {n1}, m = {m1}")
print(f"Круговой массив: {''.join(str(i) for i in range(1, n1+1))}.")
intervals1, path1 = calculate_path(n1, m1)
print(f"При длине обхода {m1} получаем интервалы: {', '.join(intervals1)}.")
print(f"Полученный путь: {path1}.")
print()
print(f"Массив 2: n = {n2}, m = {m2}")
print(f"Круговой массив: {''.join(str(i) for i in range(1, n2+1))}.")
intervals2, path2 = calculate_path(n2, m2)
print(f"При длине обхода {m2} получаем интервалы: {', '.join(intervals2)}.")
print(f"Полученный путь: {path2}.")
print()
print(f"Общий путь: {path1}{path2}")
