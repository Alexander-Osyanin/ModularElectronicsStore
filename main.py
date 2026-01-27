import unittest
from models import Product
from cart import ShoppingCart


class TestBasicStore(unittest.TestCase):
    def test_product_stock(self):
        """Базовая проверка наличия товара."""
        prod = Product("Мышь", 1500, 3)
        self.assertTrue(prod.is_in_stock())  # Должен вернуть True

    def test_cart_add_total(self):
        """Добавление и подсчет суммы."""
        cart = ShoppingCart()
        prod = Product("Клавиатура", 2000, 1)
        cart.add_item(prod)
        self.assertEqual(len(cart.items), 1)
        self.assertEqual(cart.get_total(), 2000)

    def test_cart_empty(self):
        """Пустая корзина."""
        cart = ShoppingCart()
        self.assertEqual(cart.get_total(), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)  # verbosity=2 — уровень подробности вывода тестов unittest