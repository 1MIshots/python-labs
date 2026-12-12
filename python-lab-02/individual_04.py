import math
import sys


def main():
    x = float(input())
    if not -1 <= x <= 1:
        print('Ошибка: x вне [-1, 1]', file=sys.stderr)
        return 1
    eps = 1e-10
    k = 0
    term = 1.0
    total = term
    while x != 0 and abs(term) > eps:
        if k + 1 >= 1000:
            print('Ошибка: предел членов', file=sys.stderr)
            return 1
        term *= -x * x / ((2 * k + 1) * (2 * k + 2))
        k += 1
        total += term
    remainder_bound = abs(term) if x != 0 else 0.0
    reference = math.fsum(
        (-1) ** j * x ** (2 * j) / math.factorial(2 * j)
        for j in range(50)
    )
    print(f'cos = {total:.10f}')
    print(f'Членов: {k + 1}')
    print(f'Оценка остатка: {remainder_bound:.3e}')
    print(f'Проверка 50 членов: {reference:.12f}')
    print(f'Расхождение: {abs(total - reference):.3e}')
    print(f'Расхождение с math.cos: {abs(total - math.cos(x)):.3e}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
