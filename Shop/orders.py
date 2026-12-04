from decimal import Decimal

from django.db import transaction
from django.db.models import F, Max

from .models import Orderitems, Orders, StockItems
from .pricing import TRAINING_DATE, calculate_price
from .services import get_products_ordered_last_month
from .validation import parse_quantity


class OrderError(Exception):
    """Ошибка, текст которой показывается пользователю как есть."""


def get_cart(session):
    """Корзина: {id исполнения (строкой): количество}."""
    return session.get('cart', {})


def save_cart(session, cart):
    session['cart'] = cart
    session.modified = True


def clear_cart(session):
    save_cart(session, {})


def _variant_title(stock_item):
    variant = stock_item.productvariantid
    return f'«{variant.productid.productname}», исполнение {variant.variantid.variant}'


def _get_stock_item(variant_id_raw, product_id=None):
    if not str(variant_id_raw or '').isdigit():
        raise OrderError('Выберите исполнение товара в списке, затем нажмите «Добавить в заказ».')
    stock_items = StockItems.objects.select_related(
        'productvariantid__productid', 'productvariantid__variantid'
    )
    stock_item = stock_items.filter(pk=int(variant_id_raw)).first()
    if stock_item is None or (product_id and stock_item.productvariantid.productid_id != product_id):
        raise OrderError('Выбранное исполнение не найдено. Обновите страницу и выберите исполнение заново.')
    return stock_item


def add_to_cart(session, variant_id_raw, quantity_raw, product_id):
    stock_item = _get_stock_item(variant_id_raw, product_id)
    try:
        quantity = parse_quantity(quantity_raw)
    except ValueError as error:
        raise OrderError(str(error))

    cart = get_cart(session)
    key = str(stock_item.pk)
    already_in_cart = cart.get(key, 0)
    available = stock_item.availablequantity
    title = _variant_title(stock_item)

    if available == 0:
        raise OrderError(f'{title} сейчас нет в наличии. Выберите другое исполнение.')
    if already_in_cart + quantity > available:
        can_add = available - already_in_cart
        if can_add > 0:
            hint = f'Можно добавить ещё не более {can_add} шт.'
        else:
            hint = 'Весь доступный остаток уже в вашем заказе.'
        raise OrderError(
            f'Недостаточно товара: {title}. В наличии {available} шт., '
            f'в заказе уже {already_in_cart} шт. {hint}'
        )
    cart[key] = already_in_cart + quantity
    save_cart(session, cart)


def update_cart(session, variant_id_raw, quantity_raw):
    stock_item = _get_stock_item(variant_id_raw)
    try:
        quantity = parse_quantity(quantity_raw)
    except ValueError as error:
        raise OrderError(str(error))
    if quantity > stock_item.availablequantity:
        raise OrderError(
            f'Недостаточно товара: {_variant_title(stock_item)}. '
            f'В наличии {stock_item.availablequantity} шт. Уменьшите количество.'
        )
    cart = get_cart(session)
    cart[str(stock_item.pk)] = quantity
    save_cart(session, cart)


def remove_from_cart(session, variant_id_raw):
    cart = get_cart(session)
    cart.pop(str(variant_id_raw), None)
    save_cart(session, cart)


def get_cart_items(session):
    """Позиции заказа с ценами и суммами; исчезнувшие из БД исполнения пропускаются."""
    cart = get_cart(session)
    ids = [int(key) for key in cart if str(key).isdigit()]
    stock_items = (
        StockItems.objects
        .filter(pk__in=ids)
        .select_related(
            'productvariantid__productid__manufacturerid',
            'productvariantid__variantid',
        )
        .order_by('pk')
    )
    ordered_last_month = get_products_ordered_last_month()
    items = []
    for stock_item in stock_items:
        product = stock_item.productvariantid.productid
        quantity = cart[str(stock_item.pk)]
        unit_price = calculate_price(product.currentprice, product.productid in ordered_last_month)
        items.append({
            'variant_id': stock_item.pk,
            'stock_item': stock_item,
            'product_id': product.productid,
            'manufacturer': product.manufacturerid.manufacturer,
            'product_name': product.productname,
            'variant_name': stock_item.productvariantid.variantid.variant,
            'available': stock_item.availablequantity,
            'quantity': quantity,
            'unit_price': unit_price,
            'line_total': unit_price * quantity,
        })
    return items


def get_cart_total(items):
    return sum((item['line_total'] for item in items), Decimal('0'))


def confirm_order(session, user):
    """Сохраняет заказ и уменьшает остатки. Всё или ничего (одна транзакция)."""
    items = get_cart_items(session)
    if not items:
        raise OrderError('Заказ пуст. Откройте товар в каталоге и добавьте в заказ хотя бы одну позицию.')

    with transaction.atomic():
        # Остатки перечитываем: пока пользователь выбирал, они могли измениться
        for item in items:
            fresh_available = StockItems.objects.get(pk=item['variant_id']).availablequantity
            if item['quantity'] > fresh_available:
                raise OrderError(
                    f'Заказ не оформлен: «{item["product_name"]}», исполнение {item["variant_name"]} — '
                    f'в наличии {fresh_available} шт., а в заказе {item["quantity"]} шт. '
                    'Измените количество или удалите позицию.'
                )

        next_number = (Orders.objects.aggregate(Max('number'))['number__max'] or 0) + 1
        order = Orders.objects.create(
            number=next_number,
            orderdate=TRAINING_DATE.isoformat(),  # учебная дата из задания
            userid=user,
        )
        for item in items:
            Orderitems.objects.create(
                ordersid=order,
                productvariantid=item['stock_item'].productvariantid,
                quantity=item['quantity'],
                unitprice=float(item['unit_price']),  # цена на момент оформления
            )
            # F() уменьшает остаток прямо в БД, без гонки между чтением и записью
            StockItems.objects.filter(pk=item['variant_id']).update(
                availablequantity=F('availablequantity') - item['quantity']
            )
    clear_cart(session)
    return order
