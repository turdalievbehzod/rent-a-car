"""
All tables queries
"""

users = """
        CREATE TABLE IF NOT EXISTS users (
            id         BIGSERIAL PRIMARY KEY,
            username   VARCHAR(255) UNIQUE NOT NULL,
            password   VARCHAR(128) NOT NULL,
            role       VARCHAR(20) DEFAULT 'user',
            is_login   BOOLEAN DEFAULT FALSE,
            is_active  BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) \
"""

cars = """
        CREATE TABLE IF NOT EXISTS cars (
            id         BIGSERIAL PRIMARY KEY,
            name       VARCHAR(255) NOT NULL,
            price      BIGINT NOT NULL,
            is_active  BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) \
"""

orders = """
        CREATE TABLE IF NOT EXISTS orders (
            id         BIGSERIAL PRIMARY KEY,
            user_id    BIGINT REFERENCES users(id) ON DELETE CASCADE,
            car_id     BIGINT REFERENCES cars(id) ON DELETE CASCADE,
            is_active  BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) \
"""
