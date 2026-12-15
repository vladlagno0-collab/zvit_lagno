import uuid
from datetime import datetime
from storage import games_db, orders_db
from catalog import show_catalog
from delivery import register_delivery

def create_order():
    show_catalog()
    if not games_db:
        return

    game_id = input("\nВведіть ID гри для замовлення: ").strip().upper()
    if game_id not in games_db:
        print("Гру не знайдено.")
        return

    game = games_db[game_id]
    try:
        qty = int(input("Введіть кількість: ").strip())
    except ValueError:
        print("Помилка: введіть ціле число.")
        return

    if qty <= 0 or game["stock"] < qty:
        print(f"Недостатньо товару на складі (доступно: {game['stock']}).")
        return

    customer_name = input("Ім'я клієнта: ").strip()
    email = input("Email клієнта: ").strip()
    address = ""
    if not game["is_digital"]:
        address = input("Адреса доставки (відділення пошти): ").strip()

    # Списання зі складу та видача ключів
    game["stock"] -= qty
    issued_keys = []
    if game["is_digital"]:
        for _ in range(qty):
            issued_keys.append(game["keys"].pop(0))

    order_id = f"ORD-{str(uuid.uuid4())[:6].upper()}"
    total_price = game["price"] * qty

    orders_db[order_id] = {
        "order_id": order_id,
        "customer_name": customer_name,
        "email": email,
        "game_title": game["title"],
        "quantity": qty,
        "total_price": total_price,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "status": "Оплачено"
    }

    # Автоматичне створення запису про доставку
    if game["is_digital"]:
        details = f"Ключі: {', '.join(issued_keys)}"
        dlv_id = register_delivery(order_id, customer_name, email, "Email (Цифрова)", details)
    else:
        ttn = f"NP-{str(uuid.uuid4())[:8].upper()}"
        details = f"Адреса: {address} | ТТН: {ttn}"
        dlv_id = register_delivery(order_id, customer_name, address, "Пошта (Фізична)", details)

    print(f"\nЗамовлення #{order_id} оформлено! Сума: {total_price} грн.")
    print(f"Створено завдання на доставку #{dlv_id} ({details}).")

def show_orders():
    if not orders_db:
        print("Історія замовлень порожня.")
        return

    print("\n--- ІСТОРІЯ ЗАМОВЛЕНЬ ---")
    for o_id, o in orders_db.items():
        print(f"[{o_id}] {o['created_at']} | Клієнт: {o['customer_name']} | "
              f"Товар: {o['game_title']} (x{o['quantity']}) | Сума: {o['total_price']} грн | Статус: {o['status']}")