class QueryEngine:
    def __init__(self, virtual_schema):
        self.virtual_schema = virtual_schema

    def run_query(self, query_type="sales_with_customers"):
        if query_type == "sales_with_customers":
            return self.virtual_schema.unified_sales_view()
        else:
            raise ValueError(f"Unsupported query type: {query_type}")
