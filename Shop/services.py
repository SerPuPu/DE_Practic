"""Сбор данных для каталога товаров."""
from django.contrib.staticfiles import finders
from django.db.models import Sum

from .models import Orderitems, Products, StockItems
from .pricing import (
    TRAINING_DATE,
    calculate_price,
    format_rubles,
    get_previous_month_range,
    get_stock_label,
    is_low_stock,
)

PLACEHOLDER_IMAGE = 'Shop/picture.png'
IMAGES_FOLDER = 'Shop/images/'


def get_image_path(image_name):
    """Путь к картинке товара; если файла нет, возвращается заглушка."""
    if image_name:
        path = IMAGES_FOLDER + image_name
        if finders.find(path):
            return path
    return PLACEHOLDER_IMAGE


def get_stock_totals():
    """Словарь {артикул модели: сумма остатков всех её исполнений}."""
    rows = (
        StockItems.objects
        .values('productvariantid__productid')
        .annotate(total=Sum('availablequantity'))
    )
    return {row['productvariantid__productid']: row['total'] or 0 for row in rows}


def get_products_ordered_last_month():
    """Артикулы моделей, у которых хоть одно исполнение было в заказах за прошлый месяц."""
    first_day, last_day = get_previous_month_range(TRAINING_DATE)
    # Даты хранятся строками ГГГГ-ММ-ДД, поэтому сравнение строк корректно
    product_ids = (
        Orderitems.objects
        .filter(
            ordersid__orderdate__gte=first_day.isoformat(),
            ordersid__orderdate__lte=last_day.isoformat(),
        )
        .values_list('productvariantid__productid', flat=True)
        .distinct()
    )
    return set(product_ids)


def get_catalog():
    """Список словарей с данными для карточек каталога."""
    stock_totals = get_stock_totals()
    ordered_last_month = get_products_ordered_last_month()
    products = (
        Products.objects
        .select_related('manufacturerid', 'subcategoryid__categoryid')
        .order_by('productid')
    )

    catalog = []
    for product in products:
        total_quantity = stock_totals.get(product.productid, 0)
        has_orders = product.productid in ordered_last_month
        final_price = calculate_price(product.currentprice, has_orders)
        catalog.append({
            'image': get_image_path(product.image),
            'category': product.subcategoryid.categoryid.category,
            'name': product.productname,
            'manufacturer': product.manufacturerid.manufacturer,
            'material': product.material or '—',
            'price': format_rubles(final_price),
            'old_price': None if has_orders else format_rubles(product.currentprice),
            'stock_label': get_stock_label(total_quantity),
            'is_low_stock': is_low_stock(total_quantity),
        })
    return catalog
