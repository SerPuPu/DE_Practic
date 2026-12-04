import re


def parse_quantity(raw_value):
    text = (raw_value or '').strip()
    if not text:
        raise ValueError('Укажите количество — целое число не меньше 1.')
    # Только цифры: так отсекаются дроби, минус, буквы и экспоненциальная запись
    if not re.fullmatch(r'[0-9]+', text):
        raise ValueError(
            f'Количество «{text}» указано неверно. '
            'Введите целое положительное число без букв, дробной части и знаков, например 2.'
        )
    quantity = int(text)
    if quantity < 1:
        raise ValueError('Количество должно быть не меньше 1. Введите целое число, например 1.')
    return quantity
