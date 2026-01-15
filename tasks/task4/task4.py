import sys
if len(sys.argv) != 2:
    print ("Возникла ошибка. Убедитесь, что в командную строку вводится два значения: имя скрипта и название файла с числовыми значениями")
    sys.exit(1)
file = sys.argv[1]
try:
    with open(file) as f:
        nums = [int(line.strip()) for line in f if line.strip()] 
    nums.sort()
    n = len(nums)
    if n == 0:
        print ("Ошибка. Массив пуст")
    else:
        mediana = nums[n // 2] 
        x = sum(abs(i - mediana) for i in nums)
        if x <= 20:
            print(x)
        else:
            print("Привести все элементы массива к одному числу за 20 ходов невозможно")
except FileNotFoundError:
    print(f"Файл '{file}' не найден")
    sys.exit(1)
except ValueError:
    print(f"Ошибка. Пожалуйста, убедитесь, что в файле записаны только числовые значения")
    sys.exit(1)