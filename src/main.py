from catalog import show_catalog, add_game, update_stock
from orders import create_order, show_orders
from delivery import show_deliveries, complete_delivery
from support import create_ticket, show_tickets, close_tick
def menu():
    while True:
        "\n=========================================="
        "   СИСТЕМА КЕРУВАННЯ МАГАЗИНОМ ІГОР"
        "=========================================="
        "1. Каталог товарів та запаси"
        "2. Оформлення та перегляд замовлень"
        "3. Організація доставки"
        "4. Обслуговування клієнтів (Підтримка)"
        "0. Вихід з програми"
        "------------------------------------------"

        choice = input("Оберіть розділ: ").strip()

        if choice == "1":
            print("\n[Каталог та запаси]")
            print("1. Показати всі ігри")
            print("2. Додати нову гру")
            print("3. Поповнити запаси на складі")
            sub = input("Дія: ").strip()
            if sub == "1":
                show_catalog()
            elif sub == "2":
                add_game()
            elif sub == "3":
                update_stock()

        elif choice == "2":
            print("\n[Замовлення]")
            print("1. Оформити нове замовлення")
            print("2. Переглянути історію замовлень")
            sub = input("Дія: ").strip()
            if sub == "1":
                create_order()
            elif sub == "2":
                show_orders()

        elif choice == "3":
            print("\n[Доставка]")
            print("1. Переглянути список доставок")
            print("2. Позначити доставку як виконану")
            sub = input("Дія: ").strip()
            if sub == "1":
                show_deliveries()
            elif sub == "2":
                complete_delivery()

        elif choice == "4":
            print("\n[Служба підтримки]")
            print("1. Створити звернення клієнта")
            print("2. Переглянути всі звернення")
            print("3. Закрити звернення")
            sub = input("Дія: ").strip()
            if sub == "1":
                create_ticket()
            elif sub == "2":
                show_tickets()
            elif sub == "3":
                close_ticket()

        elif choice == "0":
            print("Роботу програми завершено. До побачення!")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == '__main__':
    menu()