import asyncio
import logging

from utils import menus
from auth import login
from crud import cars, users, orders
from core import models
from core.db_settings import execute_query


logging.basicConfig(
    level="DEBUG",
    filename="logs.log",
    filemode="a",
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

async def show_user_menu():
    print(menus.user_menu)
    option = input("Choose: ")

    if option == "1":
        for car in cars.get_all_cars(active_only=True):
            print(car)

    elif option == "2":
        for order in orders.get_all_orders():
            print(order)

    elif option == "3":
        return

    return await show_user_menu()


async def show_admin_menu():
    print(menus.admin_menu)
    option = input("Choose: ")

    if option == "1":
        for car in cars.get_all_cars():
            print(car)

    elif option == "2":
        name = input("Car name: ")
        price = int(input("Price: "))
        logger.error("incorrect type, must be an integer")
        cars.add_car(name, price)

    elif option == "3":
        car_id = int(input("Car ID: "))
        cars.deactivate_car(car_id)

    elif option == "4":
        user_id = int(input("User ID: "))
        car_id = int(input("Car ID: "))
        orders.create_order(user_id, car_id)
        logger.error('incorrect type, must be an integer')
    elif option == "5":
        for order in orders.get_all_orders(active_only=True):
            print(order)

    elif option == "6":
        for order in orders.get_all_orders():
            print(order)

    elif option == "7":
        order_id = int(input("Order ID: "))
        orders.finish_order(order_id)

    elif option == "8":
        for user in users.get_all_users():
            print(user)

    elif option == "9":
        return

    return await show_admin_menu()


async def show_auth_menu():
    print(menus.auth_menu)
    option = input("Choose: ")
    if option == "1":
        await login.register()

    elif option == "2":
        role = await login.login()
        if role == "admin":
            await show_admin_menu()
        elif role == "user":
            await show_user_menu()

    elif option == "3":
        return

    return await show_auth_menu()


if __name__ == "__main__":
    # execute_query(models.users)
    # execute_query(models.cars)
    # execute_query(models.orders)
    logger.debug('Code successfully runned')
    asyncio.run(show_auth_menu())
