import sqlite3
import json

def setup_sqlite(db_path="customers.db"):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS customers")
    cur.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    cur.executemany("INSERT INTO customers (name, email) VALUES (?, ?)", [
        ("Alice", "alice@example.com"),
        ("Bob", "bob@example.com"),
        ("Charlie", "charlie@example.com"),
    ])
    conn.commit()
    conn.close()

def setup_json(file_path="sales.json"):
    sales_data = {
        "sales": [
            {"sale_id": 1, "customer_id": 1, "product": "Laptop", "amount": 1200},
            {"sale_id": 2, "customer_id": 2, "product": "Phone", "amount": 800},
            {"sale_id": 3, "customer_id": 1, "product": "Mouse", "amount": 25},
        ]
    }
    with open(file_path, "w") as f:
        json.dump(sales_data, f, indent=2)

if __name__ == "__main__":
    setup_sqlite()
    setup_json()
    print("Demo data initialized.")
