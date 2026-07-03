import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'scraper_db'
}

def save_log(url, query, data):
    """Inserts execution history into the phpMyAdmin table."""
    connection = None
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            cursor = connection.cursor()
            query_sql = """
                INSERT INTO search_logs (url, user_query, extracted_data) 
                VALUES (%s, %s, %s)
            """
            cursor.execute(query_sql, (url, query, data))
            connection.commit()
            return True
    except Error as e:
        print(f"Database Error: {e}")
        return False
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()