import mysql.connector
from mysql.connector import pooling
import os
import logging

logging.basicConfig(level=logging.INFO)

DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'your_user'),
    'password': os.environ.get('DB_PASSWORD', 'your_password'),
    'database': os.environ.get('DB_DATABASE', 'your_database')
}

connection_pool = None
try:
    connection_pool = mysql.connector.pooling.MySQLConnectionPool(
        pool_name="my_pool",
        pool_size=5,
        **DB_CONFIG
    )
    logging.info("Connection pool created successfully")

except mysql.connector.Error as e:
    logging.error(f"Error creating connection pool: {e}")

def get_db_connection():
    if connection_pool is None:
        logging.error("Connection pool is not initialized")
        return None
    try:
        return connection_pool.get_connection()
    except mysql.connector.Error as e:
        logging.error(f"Error getting connection from pool: {e}")
        return None
