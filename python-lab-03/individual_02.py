def main():
    text = input()
    first = text.find(',')
    if first == -1:
        print('Не найдено')
        return
    second = text.find(',', first + 1)
    end = len(text) if second == -1 else second
    print(f'Результат: {text[first + 1:end]!r}')


if __name__ == '__main__':
    main()
