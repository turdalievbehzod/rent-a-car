from core.db_settings import execute_query
import logging

logger = logging.getLogger(__name__)

def create_order(user_id: int, car_id: int):
    query = """
    INSERT INTO orders (user_id, car_id) VALUES (%s, %s)
    """
    params = (user_id, car_id,)
    return execute_query(query=query, params=params)


def get_all_orders(active_only=False):
    if active_only:
        query = """
        SELECT o.id, u.username, c.name
        FROM orders o
        JOIN users u ON u.id=o.user_id
        JOIN cars c ON c.id=o.car_id
        WHERE o.is_active=TRUE
        """
    else:
        query = """
        SELECT o.id, u.username, c.name, o.is_active
        FROM orders o
        JOIN users u ON u.id=o.user_id
        JOIN cars c ON c.id=o.car_id
        """
    return execute_query(query=query, fetch="all")


def finish_order(order_id: int):
    query = "UPDATE orders SET is_active=FALSE WHERE id=%s"
    params=(order_id,)
    return execute_query(query=query, params=params)
