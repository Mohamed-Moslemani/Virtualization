class VirtualSchema:
    def __init__(self, sqlite_connector, json_connector):
        self.sqlite_connector = sqlite_connector
        self.json_connector = json_connector

    def unified_sales_view(self):
        customers = self.sqlite_connector.fetch_customers()
        sales = self.json_connector.fetch_sales()

        merged = sales.merge(customers, left_on="customer_id", right_on="id")
        return merged[["sale_id", "product", "amount", "name", "email"]]
