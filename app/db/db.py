import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv

load_dotenv()
def db_config():
    return {
        'host': os.getenv('DB_HOST'),
        'port': os.getenv('DB_PORT'),
        'database': os.getenv('DB_NAME'),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD')
    }


def db_connection():
    config = db_config()
    conn = psycopg2.connect(
        host=config['host'],
        port=config['port'],
        database=config['database'],
        user=config['user'],
        password=config['password'],
        cursor_factory=RealDictCursor  # Позволяет обращаться к колонкам по именам
    )
    conn.autocommit = False
    return conn


def init_db():
    conn = db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL UNIQUE
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                price DECIMAL(10, 2) NOT NULL,
                url VARCHAR(500) DEFAULT '',
                category_id INTEGER NOT NULL,
                FOREIGN KEY (category_id) REFERENCES categories (id) ON DELETE CASCADE
            )
        ''')
        
        conn.commit()
        print("База данных инициализирована")
    except Exception as e:
        conn.rollback()
        print(f"Ошибка при инициализации БД: {e}")
        raise
    finally:
        cursor.close()
        conn.close()


def execute_query(query, params=None, return_cursor=False):
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params or ())
        conn.commit()
        
        if return_cursor:
            return cursor, conn
        else:
            cursor.close()
            conn.close()
            return None
            
    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        raise e


def fetch_all(query, params=None):
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params or ())
        results = cursor.fetchall()
        return results
    finally:
        cursor.close()
        conn.close()


def fetch_one(query, params=None):
    conn = db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params or ())
        result = cursor.fetchone()
        return result
    finally:
        cursor.close()
        conn.close()


def execute_transaction(queries_with_params):
    conn = db_connection()
    cursor = conn.cursor()
    try:
        for query, params in queries_with_params:
            cursor.execute(query, params or ())
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()