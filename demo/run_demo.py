from connectors.sqlite_connector import SQLiteConnector
from connectors.json_connector import JSONConnector
from core.virtual_schema import VirtualSchema
from core.query_engine import QueryEngine

if __name__ == "__main__":
    sqlite_connector = SQLiteConnector("customers.db")
    json_connector = JSONConnector("sales.json")

    schema = VirtualSchema(sqlite_connector, json_connector)

    engine = QueryEngine(schema)

    result = engine.run_query("sales_with_customers")
    print(result)
