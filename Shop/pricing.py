from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

# Учебная дата, от которой считаются цены и оформляются новые заказы
TRAINING_DATE = date(2027, 6, 1)

DISCOUNT_PERCENT = Decimal('25')
LOW_STOCK_LIMIT = 5        # до этого значения включительно выводится «мало»
HIGHLIGHT_STOCK_LIMIT = 3  # до этого значения включительно карточка подсвечивается


def get_previous_month_range(today=TRAINING_DATE):
    """Возвращает первый и последний день календарного месяца перед today."""
    last_day = today.replace(day=1) - timedelta(days=1)
    return last_day.replace(day=1), last_day


def calculate_price(base_price, has_orders_last_month):
    """Цена в рублях с округлением до копеек.

    Если хотя бы одно исполнение модели было в заказах за прошлый месяц,
    возвращается базовая цена, иначе применяется скидка.
    """
    price = Decimal(str(base_price))
    if not has_orders_last_month:
        price = price * (Decimal('100') - DISCOUNT_PERCENT) / Decimal('100')
    # ROUND_HALF_UP — привычное «школьное» округление (0,005 -> 0,01)
    return price.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def get_stock_label(total_quantity):
    """Текстовая метка остатка: «много» (больше 5) или «мало» (0–5)."""
    return 'много' if total_quantity > LOW_STOCK_LIMIT else 'мало'


def is_low_stock(total_quantity):
    """Нужно ли подсвечивать карточку (остаток от 0 до 3 включительно)."""
    return total_quantity <= HIGHLIGHT_STOCK_LIMIT


def format_rubles(amount):
    """12345.6 -> '12 345,60 ₽' (пробел неразрывный)."""
    text = f'{amount:,.2f}'.replace(',', ' ').replace('.', ',')
    return f'{text} ₽'
