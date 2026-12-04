from datetime import date
from decimal import Decimal

from django.test import SimpleTestCase

from .pricing import (
    calculate_price,
    format_rubles,
    get_previous_month_range,
    get_stock_label,
    is_low_stock,
)
from .validation import parse_quantity


class PricingTests(SimpleTestCase):
    def test_previous_month_is_may_2027(self):
        self.assertEqual(
            get_previous_month_range(date(2027, 6, 1)),
            (date(2027, 5, 1), date(2027, 5, 31)),
        )

    def test_base_price_when_ordered_last_month(self):
        self.assertEqual(calculate_price(3490.0, True), Decimal('3490.00'))

    def test_discount_when_not_ordered_last_month(self):
        self.assertEqual(calculate_price(3490.0, False), Decimal('2617.50'))

    def test_rounding_to_kopecks(self):
        # 1 999,99 * 0,75 = 1 499,9925 -> 1 499,99
        self.assertEqual(calculate_price(1999.99, False), Decimal('1499.99'))
        # 3,33 * 0,75 = 2,4975 -> 2,50
        self.assertEqual(calculate_price(3.33, False), Decimal('2.50'))

    def test_stock_label(self):
        self.assertEqual(get_stock_label(6), 'много')
        self.assertEqual(get_stock_label(5), 'мало')
        self.assertEqual(get_stock_label(0), 'мало')

    def test_highlight_limit(self):
        self.assertTrue(is_low_stock(0))
        self.assertTrue(is_low_stock(3))
        self.assertFalse(is_low_stock(4))

    def test_format_rubles(self):
        self.assertEqual(format_rubles(Decimal('12345.6')), '12 345,60 ₽')


class QuantityValidationTests(SimpleTestCase):
    def test_valid_quantity(self):
        self.assertEqual(parse_quantity(' 3 '), 3)

    def test_invalid_quantities(self):
        for raw in ['', None, '0', '-1', '1.5', '1,5', 'abc', '1e3', '2 3']:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_quantity(raw)
