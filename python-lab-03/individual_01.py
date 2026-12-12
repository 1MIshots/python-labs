def main():
    text = input()
    start = 0
    found = False
    while (position := text.find('нн', start)) != -1:
        print(text[position:position + 2])
        found = True
        start = position + 2
    if not found:
        print('Не найдено')


if __name__ == '__main__':
    main()
