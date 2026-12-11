from pathlib import Path
import numpy as np
import pandas as pd

def generate(output="data/generated", seed=17, n_customers=3000, n_orders=12000):
    """Create synthetic relational marketplace data with a known planted incident."""
    rng=np.random.default_rng(seed); p=Path(output); p.mkdir(parents=True,exist_ok=True)
    origin=pd.Timestamp("2024-01-01")
    customers=pd.DataFrame({
      "customer_id":np.arange(1,n_customers+1),
      "signup_date":origin+pd.to_timedelta(rng.integers(0,500,n_customers),unit="D"),
      "region":rng.choice(["North","South","East","West"],n_customers,p=[.25,.24,.23,.28]),
      "channel":rng.choice(["Organic","Paid Search","Social","Referral"],n_customers)
    })
    products=pd.DataFrame({"product_id":np.arange(1,121),
      "category":rng.choice(["Electronics","Home","Fashion","Beauty","Sports","Books"],120),
      "unit_cost":rng.uniform(8,180,120).round(2)})
    dates=origin+pd.to_timedelta(rng.integers(0,540,n_orders),unit="D")
    cid=rng.integers(1,n_customers+1,n_orders)
    orders=pd.DataFrame({"order_id":np.arange(100001,100001+n_orders),"customer_id":cid,
      "product_id":rng.integers(1,121,n_orders),"order_date":dates,
      "quantity":rng.integers(1,4,n_orders),"unit_price":rng.uniform(15,260,n_orders).round(2),
      "status":rng.choice(["delivered","cancelled","returned"],n_orders,p=[.91,.055,.035])})
    orders["region"]=orders.customer_id.map(customers.set_index("customer_id").region)
    incident_start=pd.Timestamp(orders.order_date.max()).normalize()-pd.Timedelta(days=44)
    mask=(orders.region.eq("West"))&(orders.order_date.ge(incident_start))
    orders.loc[mask,"unit_price"]*=.78
    cancel=mask&(rng.random(n_orders)<.22)
    orders.loc[cancel,"status"]="cancelled"
    orders["order_value"]=(orders.quantity*orders.unit_price).round(2)
    orders["delivery_days"]=np.clip(rng.normal(4.5,2,n_orders),1,18)
    orders.loc[mask,"delivery_days"]+=3.5
    orders["customer_type"]=np.where(orders.customer_id%4==0,"returning","new")
    for name,df in [("customers",customers),("products",products),("orders",orders)]:
        df.to_csv(p/f"{name}.csv",index=False)
    pd.DataFrame([{"region":"West","incident_start":incident_start.date().isoformat(),
      "known_driver":"Planted order-value, cancellation and delivery deterioration"}]).to_csv(p/"ground_truth.csv",index=False)
    return {"customers":customers,"products":products,"orders":orders}
