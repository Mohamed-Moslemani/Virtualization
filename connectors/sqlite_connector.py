import sqlite3
import pandas as pd

class SQLiteConnector:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)

    def fetch_customers(self):
        query = "SELECT id, name, email FROM customers"
        return pd.read_sql(query, self.conn)
