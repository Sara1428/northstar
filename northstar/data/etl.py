from pathlib import Path
import pandas as pd
from northstar.data.db import load

def ingest(folder="data/generated"):
    p=Path(folder)
    t={"orders":pd.read_csv(p/"orders.csv"),"customers":pd.read_csv(p/"customers.csv"),"products":pd.read_csv(p/"products.csv")}
    required={"orders":{"order_id","customer_id","order_date","status","order_value","region"},
              "customers":{"customer_id","region"},"products":{"product_id","category"}}
    for n,cols in required.items():
        missing=cols-set(t[n].columns)
        if missing: raise ValueError(f"{n} missing columns: {missing}")
    if t["orders"].order_id.duplicated().any(): raise ValueError("Duplicate order IDs")
    if t["orders"][["order_value","quantity"]].isna().any().any(): raise ValueError("Null order fields")
    load(t); return t
