import sys
if len(sys.argv) != 3:
    print ("Ошибка. Пожалуйста, запустите программу, указав два файла (помимо имени скрипта): в первом файле должны быть значения координат центра и радиуса эллипса, а во втором файле координаты точек")
    sys.exit(1)
ellips = sys.argv[1]
dots = sys.argv[2]
try:
    with open(ellips) as n:
        x0, y0 = map(float, n.readline().split()) 
        a, b = map(float, n.readline().split()) 
except FileNotFoundError:
    print(f"Файл '{ellips}' не найден")
    sys.exit(1)
except ValueError:
    print("Ошибка. Пожалуйста, убедитесь, что в файле с координатами центра и радиуса эллипса записаны числовые значения и повторите запуск программы")
    sys.exit(1)
try:
    with open(dots) as f:
        for line in f:
            if not line.strip():
                continue
            x, y = map(float, line.split())
            value = ((x - x0) ** 2) / (a ** 2) + ((y - y0) ** 2) / (b ** 2)
            if value == 1: 
                print(0)
            elif value < 1:
                print(1)
            else:
                print(2)
except FileNotFoundError:
    print(f"Файл '{dots}' не найден")
    sys.exit(1)
except ValueError:
    print("Пожалуйста, убедитесь, что в файле с координатами точек записаны только числовые значения и повторите запуск программы")
    sys.exit(1)
