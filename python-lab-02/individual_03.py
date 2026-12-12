import sys


def main():
    amount = int(input())
    if not 0 <= amount <= 100000:
        print('Ошибка: сумма вне [0, 100000]', file=sys.stderr)
        return 1
    remaining = amount
    for denomination in (500, 100, 10, 5, 2, 1):
        count, remaining = divmod(remaining, denomination)
        print(f'{denomination} руб.: {count}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
