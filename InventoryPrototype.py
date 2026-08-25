import sqlite3


connection = sqlite3.connect("inventory.db")
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

#Initially I only want these four columns, but I can add more later if needed. I want to make sure that the sku is unique and that the quantity is always a non-negative integer.
#
cursor.execute("""
    CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT NOT NULL UNIQUE,
    item TEXT NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 0
    )
""")

connection.commit()


def add_item(sku, item, quantity):
    cursor.execute("INSERT INTO inventory (sku, item, quantity) VALUES (?, ?, ?)", (sku, item, quantity))
    connection.commit()

def update_quantity(sku, quantity):
    cursor.execute("UPDATE inventory SET quantity = quantity + ? WHERE sku = ?", (quantity, sku))
    connection.commit()

def get_item(sku):
    cursor.execute("SELECT * FROM inventory WHERE sku = ?", (sku,))
    return cursor.fetchone()

def delete_item(sku):
    cursor.execute("DELETE FROM inventory WHERE sku = ?", (sku,))
    connection.commit()

