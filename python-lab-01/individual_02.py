n = int(input())
digit = int(input())

hundreds = n // 100
tail = n % 100
result = hundreds * 1000 + digit * 100 + tail
print(f'Результат: {result}')
