def move_first_to_end(word):
    return word[1:] + word[0]


def main():
    word = 'рпроцессо'
    print(f'Результат: {move_first_to_end(word)}')


if __name__ == '__main__':
    main()
