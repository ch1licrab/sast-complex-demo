import sqlite3

def get_connection():
    return sqlite3.connect("enterprise_orders.db")

def find_orders_unsafe(customer_filter: str, sort_column: str):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"SELECT id, item, total FROM orders WHERE customer = '{customer_filter}' ORDER BY {sort_column}"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows

def find_orders_safe(customer_filter: str):
    # False-positive control: properly parameterized query
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, item, total FROM orders WHERE customer = ?", (customer_filter,))
    rows = cursor.fetchall()
    conn.close()
    return rows
