import sys


def main():
    numbers = list(map(int, input().split()))
    if len(numbers) != 10:
        print('Ошибка: требуется 10 чисел', file=sys.stderr)
        return 1
    total = count = 0
    for number in numbers:
        if 2 < number < 20 and number % 8 == 0:
            total += number
            count += 1
    selected = [x for x in numbers if 2 < x < 20 and x % 8 == 0]
    print(f'Сумма: {total}')
    print(f'Количество: {count}')
    print(f'Проверка: {sum(selected)}, {len(selected)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
