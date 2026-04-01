#!/usr/bin/env python3

def fib(n):
    """
    Рекурсивно вычисляет n-ое число Фибоначчи.
    Последовательность: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
    """
    if n == 1:
        return 0
    elif n == 2:
        return 1
    return fib(n - 1) + fib(n - 2)

def main():
    try:
        n = int(input("Введите номер числа Фибоначчи: "))
        if n <= 0:
            print("Пожалуйста, введите положительное число")
            return
        result = fib(n)
        print(f"fib({n}) = {result}")
    except ValueError:
        print("Пожалуйста, введите целое число")

if __name__ == "__main__":
    main()
