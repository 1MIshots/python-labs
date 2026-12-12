monitor = float(input())
system_unit = float(input())
keyboard = float(input())
mouse = float(input())
n = int(input())

unit_cost = monitor + system_unit + keyboard + mouse
print(f'Три компьютера: {3 * unit_cost:.2f}')
print(f'Компьютеров ({n}): {n * unit_cost:.2f}')
