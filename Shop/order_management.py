from datetime import date
from decimal import Decimal

from django.db import transaction
from django.db.models import F

from .current_user import get_full_name
from .models import Orderitems, Orders, StockItems
from .orders import OrderError
from .pricing import TRAINING_DATE, format_rubles


def _money(value):
    return Decimal(str(value)).quantize(Decimal('0.01'))


def _build_items(order_items):
    items = []
    for order_item in order_items:
        variant = order_item.productvariantid
        product = variant.productid
        unit_price = _money(order_item.unitprice)
        items.append({
            'id': order_item.pk,
            'manufacturer': product.manufacturerid.manufacturer,
            'product_name': product.productname,
            'variant_name': variant.variantid.variant,
            'quantity': order_item.quantity,
            'unit_price': format_rubles(unit_price),
            'line_total_value': unit_price * order_item.quantity,
            'line_total': format_rubles(unit_price * order_item.quantity),
        })
    return items


def _items_queryset():
    return Orderitems.objects.select_related(
        'productvariantid__productid__manufacturerid',
        'productvariantid__variantid',
    ).order_by('pk')


def get_orders_list():
    orders = list(
        Orders.objects
        .select_related('userid')
        .order_by('-orderdate', '-number')
    )
    totals = {order.pk: Decimal('0') for order in orders}
    for order_item in Orderitems.objects.all():
        totals[order_item.ordersid_id] = (
            totals.get(order_item.ordersid_id, Decimal('0'))
            + _money(order_item.unitprice) * order_item.quantity
        )
    return [
        {
            'id': order.pk,
            'number': order.number,
            'date': order.orderdate,
            'client': get_full_name(order.userid),
            'total': format_rubles(totals[order.pk]),
        }
        for order in orders
    ]


def get_order_details(order_id):
    order = Orders.objects.select_related('userid').filter(pk=order_id).first()
    if order is None:
        return None
    items = _build_items(_items_queryset().filter(ordersid=order))
    total = sum((item['line_total_value'] for item in items), Decimal('0'))
    return {
        'id': order.pk,
        'number': order.number,
        'date': order.orderdate,
        'client': get_full_name(order.userid),
        'items': items,
        'total': format_rubles(total),
    }


def delete_order(order_id):
    order = Orders.objects.filter(pk=order_id).first()
    if order is None:
        raise OrderError('Заказ не найден: возможно, он уже удалён. Обновите список заказов.')
    with transaction.atomic():
        for order_item in Orderitems.objects.filter(ordersid=order):
            _return_to_stock(order_item)
        Orderitems.objects.filter(ordersid=order).delete()
        Orders.objects.filter(pk=order.pk).delete()
    return order.number


def delete_order_item(order_id, item_id):
    order_item = Orderitems.objects.filter(pk=item_id, ordersid=order_id).first()
    if order_item is None:
        raise OrderError('Позиция не найдена: возможно, она уже удалена. Обновите страницу заказа.')
    with transaction.atomic():
        _return_to_stock(order_item)
        Orderitems.objects.filter(pk=order_item.pk).delete()


def _return_to_stock(order_item):
    StockItems.objects.filter(pk=order_item.productvariantid_id).update(
        availablequantity=F('availablequantity') + order_item.quantity
    )


def update_order_date(order_id, raw_date):
    order = Orders.objects.filter(pk=order_id).first()
    if order is None:
        raise OrderError('Заказ не найден: возможно, он уже удалён.')
    try:
        new_date = date.fromisoformat((raw_date or '').strip())
    except ValueError:
        raise OrderError(
            'Дата указана неверно. Выберите дату в календаре или введите её в формате ГГГГ-ММ-ДД, '
            'например 2027-05-24.'
        )
    if new_date > TRAINING_DATE:
        raise OrderError(
            f'Дата заказа не может быть позже учебной даты ({TRAINING_DATE.isoformat()}). '
            'Выберите более раннюю дату.'
        )
    if new_date.year < 2000:
        raise OrderError('Дата слишком ранняя. Укажите дату не раньше 2000 года.')
    Orders.objects.filter(pk=order.pk).update(orderdate=new_date.isoformat())
