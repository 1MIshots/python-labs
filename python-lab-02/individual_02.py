from fractions import Fraction
import sys


def main():
    x1, y1, r1, x2, y2, r2 = (Fraction(input()) for _ in range(6))
    if r1 <= 0 or r2 <= 0:
        print('Ошибка: радиусы должны быть положительными', file=sys.stderr)
        return 1
    distance_squared = (x1 - x2) ** 2 + (y1 - y2) ** 2
    inner_squared = (r1 - r2) ** 2
    outer_squared = (r1 + r2) ** 2
    if distance_squared == 0 and r1 == r2:
        print('Бесконечно много')
    elif distance_squared < inner_squared or distance_squared > outer_squared:
        print(0)
    elif distance_squared == inner_squared or distance_squared == outer_squared:
        print(1)
    else:
        print(2)
    return 0


if __name__ == '__main__':
    sys.exit(main())
