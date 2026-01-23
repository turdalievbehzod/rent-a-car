from core.db_settings import execute_query
import logging

logger = logging.getLogger(__name__)


def add_car(name: str, price: int):
    query = """
    INSERT INTO cars (name, price) VALUES (%s, %s)
    """
    params = (name, price,)
    return execute_query(query=query, params=params)


def get_all_cars(active_only=False):
    if active_only:
        query = "SELECT * FROM cars WHERE is_active=TRUE"
    else:
        query = "SELECT * FROM cars"
    return execute_query(query, fetch="all")


def deactivate_car(car_id: int):
    query = "UPDATE cars SET is_active=FALSE WHERE id=%s"
    return execute_query(query, (car_id,))
