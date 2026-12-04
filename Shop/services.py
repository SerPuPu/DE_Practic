"""Сбор данных для каталога товаров и страницы товара."""
from django.contrib.staticfiles import finders
from django.db.models import Sum

from .models import Categories, Orderitems, Products, StockItems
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


def _build_card(product, total_quantity, has_orders):
    """Данные одной модели для каталога и страницы товара."""
    final_price = calculate_price(product.currentprice, has_orders)
    return {
        'id': product.productid,
        'image': get_image_path(product.image),
        'category': product.subcategoryid.categoryid.category,
        'category_id': product.subcategoryid.categoryid_id,
        'name': product.productname,
        'manufacturer': product.manufacturerid.manufacturer,
        'material': product.material or '—',
        'description': product.description or '',
        'price_value': final_price,
        'price': format_rubles(final_price),
        'old_price': None if has_orders else format_rubles(product.currentprice),
        'stock_label': get_stock_label(total_quantity),
        'is_low_stock': is_low_stock(total_quantity),
    }


def _products_queryset():
    return Products.objects.select_related('manufacturerid', 'subcategoryid__categoryid')


def get_categories():
    return Categories.objects.order_by('category')


def get_catalog(search='', category_id=None, ordering=''):
    """Каталог с поиском, фильтром по категории и сортировкой по цене со скидкой.

    Все три условия применяются вместе.
    """
    stock_totals = get_stock_totals()
    ordered_last_month = get_products_ordered_last_month()

    catalog = []
    for product in _products_queryset().order_by('productid'):
        card = _build_card(
            product,
            stock_totals.get(product.productid, 0),
            product.productid in ordered_last_month,
        )
        catalog.append(card)

    if category_id:
        catalog = [card for card in catalog if card['category_id'] == category_id]

    search = search.strip().casefold()
    if search:
        # Фильтруем в Python: LIKE в SQLite не различает регистр только для латиницы,
        # а нам нужен поиск без учёта регистра и для кириллицы
        catalog = [
            card for card in catalog
            if search in card['name'].casefold() or search in card['description'].casefold()
        ]

    if ordering in ('asc', 'desc'):
        catalog.sort(key=lambda card: card['price_value'], reverse=(ordering == 'desc'))
    return catalog


def get_product_details(product_id):
    """Карточка модели и остатки по каждому исполнению; None, если модели нет."""
    product = _products_queryset().filter(productid=product_id).first()
    if product is None:
        return None

    stock_items = (
        StockItems.objects
        .filter(productvariantid__productid=product)
        .select_related('productvariantid__variantid')
        .order_by('productvariantid')
    )
    variants = [
        {
            'id': stock_item.pk,
            'name': stock_item.productvariantid.variantid.variant,
            'available': stock_item.availablequantity,
        }
        for stock_item in stock_items
    ]
    total_quantity = sum(variant['available'] for variant in variants)
    has_orders = product.productid in get_products_ordered_last_month()
    card = _build_card(product, total_quantity, has_orders)
    card['variants'] = variants
    return card
