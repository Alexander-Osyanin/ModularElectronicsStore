class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def is_in_stock(self) -> bool:  # Типизация
        """Проверяет наличие товара на складе."""
        return self.quantity > 0

    def __str__(self) -> str:  # Сразу возвращает нужный текст
        return f"{self.name}: {self.price} руб. (на складе: {self.quantity})"
