import sys


def nonnegative(text):
    value = int(text)
    if value < 0:
        raise ValueError
    return value


def main():
    try:
        n = nonnegative(input())
    except ValueError:
        print('Ошибка: число смен', file=sys.stderr)
        return 1
    totals = {}
    for _ in range(n):
        team = input().strip()
        count_text = input()
        try:
            if not team:
                raise ValueError
            count = nonnegative(count_text)
        except ValueError:
            print('Ошибка: запись отклонена')
            continue
        totals[team] = totals.get(team, 0) + count
    try:
        threshold = nonnegative(input())
    except ValueError:
        print('Ошибка: порог', file=sys.stderr)
        return 1
    selected = {team: count for team, count in totals.items() if count >= threshold}
    print(f'Накоплено: {dict(sorted(totals.items()))}')
    print(f'Отбор: {dict(sorted(selected.items()))}')
    if not selected:
        print('Совпадений нет')
    print(f'Всего деталей: {sum(totals.values())}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
