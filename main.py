from models import Product
from cart import ShoppingCart

if __name__ == "__main__":
    # Создание товаров
    laptop = Product("Ноутбук", 50000, 5)
    mouse = Product("Мышь", 1500, 10)
    keyboard = Product("Клавиатура", 3000, 3)

    # Создание корзины и сценарий
    cart = ShoppingCart()
    cart.add_item(laptop, 1)
    cart.add_item(mouse, 2)
    cart.add_item(keyboard, 1)

    # Вывод чека
    print("=== Чек из магазина ===")
    for item in cart.items:
        print(item)
    print(f"Итого к оплате: {cart.get_total():.2f} руб.")
    print("==============================")
