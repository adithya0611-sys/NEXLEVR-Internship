import sqlite3

connection = sqlite3.connect("inventory.db")

connection.execute("""
CREATE TABLE IF NOT EXISTS products (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    price_sek INTEGER NOT NULL CHECK(price_sek >= 0),
    stock INTEGER NOT NULL CHECK(stock >= 0)
)
""")

products = [
    ("P001", "Arduino Uno", 299, 5),
    ("P002", "Breadboard", 79, 25),
    ("P003", "Raspberry Pi 5", 899, 8),
    ("P004", "LED Pack", 49, 100),
    ("P005", "DC Motor", 89, 6),
    ("P006", "Jumper Wires", 59, 40)
]

connection.executemany(
    "INSERT OR IGNORE INTO products VALUES (?, ?, ?, ?)",
    products
)

connection.commit()
connection.close()

print("Inventory database created successfully.")
