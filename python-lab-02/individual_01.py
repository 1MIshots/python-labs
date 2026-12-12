from decimal import Decimal
import sys


def main():
    wallpaper = Decimal(input())
    paint = Decimal(input())
    if not all(x.is_finite() and x >= 0 for x in (wallpaper, paint)):
        print('Ошибка: цены должны быть неотрицательными', file=sys.stderr)
        return 1
    subtotal = 8 * wallpaper + 2 * paint
    if subtotal < 200:
        discount = 0
    elif subtotal < 500:
        discount = 3
    elif subtotal < 800:
        discount = 5
    elif subtotal <= 1000:
        discount = 7
    else:
        discount = 9
    total = subtotal * (100 - discount) / 100
    print(f'Скидка: {discount}%')
    print(f'К оплате: {total:.2f} руб.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
