from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from northstar.config import DB_URL

def engine():
    if DB_URL.startswith("sqlite:///"):
        Path(DB_URL.replace("sqlite:///","")).parent.mkdir(parents=True,exist_ok=True)
        return create_engine(DB_URL,connect_args={"check_same_thread":False})
    return create_engine(DB_URL,pool_pre_ping=True)

def load(tables):
    e=engine()
    for name,df in tables.items(): df.to_sql(name,e,if_exists="replace",index=False)
    with e.begin() as c:
        c.exec_driver_sql("CREATE INDEX IF NOT EXISTS ix_orders_date ON orders(order_date)")
        c.exec_driver_sql("CREATE INDEX IF NOT EXISTS ix_orders_region ON orders(region)")
    return e

def query(sql):
    s=sql.strip().lower()
    if not (s.startswith("select") or s.startswith("with")): raise ValueError("Read-only SELECT/WITH queries only.")
    if any(x in s for x in ["insert ","update ","delete ","drop ","alter ","attach ","pragma "]): raise ValueError("Unsafe SQL blocked.")
    with engine().connect() as c: return pd.read_sql_query(sql,c)
