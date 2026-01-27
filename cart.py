from models import Product


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product: Product, count: int = 1):  # Значения по умолчанию
        """Добавляет товар в корзину с указанным количеством."""
        if product.is_in_stock() and count > 0:
            for i in range(count):
                self.items.append(product)
        else:
            print(f"Товар {product.name} недоступен или количество некорректно.")

    def remove_item(self, product: Product):
        """Удаляет первое вхождение товара из корзины."""
        if product in self.items:
            self.items.remove(product)
            print(f"Товар {product.name} удален из корзины.")
        else:
            print(f"Товар {product.name} не найден в корзине.")

    def get_total(self) -> float:
        """Возвращает общую сумму корзины."""
        return sum(item.price for item in self.items)
