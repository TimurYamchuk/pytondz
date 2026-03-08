import sqlite3

def init_db():
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT)')
    # Додамо трохи тестових даних, якщо таблиця порожня
    cursor.execute('SELECT COUNT(*) FROM products')
    if cursor.fetchone()[0] == 0:
        products = [(f"Товар {i}",) for i in range(1, 101)]
        cursor.executemany('INSERT INTO products (name) VALUES (?)', products)
        conn.commit()
    conn.close()

def get_products(page: int, size: int):
    offset = (page - 1) * size
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM products")
    total_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT id, name FROM products LIMIT ? OFFSET ?", (size, offset))
    rows = cursor.fetchall()
    conn.close()
    
    return [{"id": r[0], "name": r[1]} for r in rows], total_count