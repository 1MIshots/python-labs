from math import isfinite
from statistics import mean
import sys


def main():
    measurements = tuple(map(float, input().split()))
    if not measurements or not all(map(isfinite, measurements)):
        print('Ошибка: нужен непустой кортеж конечных чисел', file=sys.stderr)
        return 1
    summary = min(measurements), max(measurements), mean(measurements)
    minimum, maximum, average = summary
    print(f'Исходный кортеж: {measurements}')
    print(f'Минимум: {minimum:.6f}')
    print(f'Максимум: {maximum:.6f}')
    print(f'Среднее: {average:.6f}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
