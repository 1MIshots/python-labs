from math import isfinite
import sys


def main():
    numbers = list(map(float, input().split()))
    if not numbers or not all(map(isfinite, numbers)):
        print('Ошибка: нужен непустой список конечных чисел', file=sys.stderr)
        return 1
    a = float(input())
    b = float(input())
    if not (isfinite(a) and isfinite(b) and a <= b):
        print('Ошибка: требуется a <= b', file=sys.stderr)
        return 1
    maximum = 0
    count = 0
    for i, number in enumerate(numbers):
        if a <= number <= b:
            count += 1
        if number > numbers[maximum]:
            maximum = i
    tail_sum = sum(numbers[maximum + 1:])
    ordered = sorted(numbers, key=abs, reverse=True)
    print(f'Исходный: {numbers}')
    print(f'Количество в отрезке: {count}')
    print(f'Первый максимум: {maximum}')
    print(f'Сумма после: {tail_sum:.6f}')
    print(f'По убыванию модуля: {ordered}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
