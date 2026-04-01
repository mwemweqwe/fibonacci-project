#!/usr/bin/env python3

def fib(n):
    """
    Итеративно вычисляет и возвращает список первых n чисел Фибоначчи.
    Последовательность: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
    """
    if n <= 0:
        return []
    
    if n == 1:
        return [0]
    
    # Инициализация списка с первыми двумя числами
    result = [0, 1]
    
    # Итеративное вычисление остальных чисел
    for i in range(2, n):
        result.append(result[i-1] + result[i-2])
    
    return result


def main():
    try:
        n = int(input("Введите количество чисел Фибоначчи: "))
        if n <= 0:
            print("Пожалуйста, введите положительное число")
            return
        
        numbers = fib(n)
        
        # Вывод каждого числа на отдельной строке
        for num in numbers:
            print(num)
            
    except ValueError:
        print("Пожалуйста, введите целое число")


if __name__ == "__main__":
    main()
