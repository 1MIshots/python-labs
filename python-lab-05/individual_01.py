import string

U = set(string.ascii_lowercase)


def calculate(a, b, c, d):
    if not (a | b | c | d) <= U:
        raise ValueError('Элемент вне универсума')
    x = (a | b) & d
    y = ((U - a) & d) | (c - b)
    return x, y


def format_set(values):
    return str(sorted(values)) if values else '∅'


if __name__ == '__main__':
    x, y = calculate(set('bknoq'), set('abku'), set('op'), set('amnyz'))
    print('X:', format_set(x))
    print('Y:', format_set(y))
