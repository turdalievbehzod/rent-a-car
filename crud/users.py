from core.db_settings import execute_query
import logging

logger = logging.getLogger(__name__)


def create_user(username: str, password: str, role: str = "user"):
    query = """
    INSERT INTO users (username, password, role) VALUES (%s, %s, %s)
    """
    params = (username, password, role,)
    return execute_query(query, params=params)


def get_user_by_username(username: str):
    query = "SELECT * FROM users WHERE username=%s AND is_active=TRUE"
    params = (username,)
    return execute_query(query=query, params=params, fetch="one")


def set_user_login(user_id: int, status: bool):
    query = "UPDATE users SET is_login=%s WHERE id=%s"
    params = (status, user_id,)
    return execute_query(query=query, params=params)


def get_all_users():
    query = "SELECT id, username, role FROM users"
    return execute_query(query=query, fetch="all")
