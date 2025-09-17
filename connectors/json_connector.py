import json
import pandas as pd
from pathlib import Path

class JSONConnector:
    def __init__(self, json_path):
        self.json_path = Path(json_path)

    def fetch_sales(self):
        with open(self.json_path, "r") as f:
            data = json.load(f)
        return pd.DataFrame(data["sales"])
