import numpy as np
import pandas as pd
from northstar.data.db import query

def kpis():
    return query("""SELECT COUNT(*) orders,
      SUM(CASE WHEN status='delivered' THEN order_value ELSE 0 END) revenue,
      AVG(CASE WHEN status='delivered' THEN order_value END) avg_order_value,
      AVG(CASE WHEN status='cancelled' THEN 1.0 ELSE 0 END) cancellation_rate,
      AVG(delivery_days) avg_delivery_days FROM orders""").iloc[0].to_dict()

def regions():
    return query("""SELECT region,COUNT(*) orders,
      SUM(CASE WHEN status='delivered' THEN order_value ELSE 0 END) revenue,
      AVG(CASE WHEN status='cancelled' THEN 1.0 ELSE 0 END) cancellation_rate,
      AVG(delivery_days) avg_delivery_days,
      AVG(CASE WHEN status='delivered' THEN order_value END) avg_order_value
      FROM orders GROUP BY region ORDER BY revenue DESC""")

def monthly():
    return query("""SELECT substr(order_date,1,7) month,
      SUM(CASE WHEN status='delivered' THEN order_value ELSE 0 END) revenue
      FROM orders GROUP BY 1 ORDER BY 1""")

def categories():
    return query("""SELECT p.category,SUM(CASE WHEN o.status='delivered' THEN o.order_value ELSE 0 END) revenue
      FROM orders o JOIN products p ON p.product_id=o.product_id GROUP BY p.category ORDER BY revenue DESC""")

def anomalies():
    d=regions(); out=[]
    for metric in ["cancellation_rate","avg_delivery_days","avg_order_value"]:
        x=d[metric].astype(float); med=x.median(); mad=np.median(np.abs(x-med))
        scale=1.4826*mad if mad else (x.std() or 1)
        for _,r in d.iterrows():
            z=(r[metric]-med)/scale
            if abs(z)>1.25: out.append({"region":r.region,"metric":metric,"value":r[metric],"robust_z":z})
    return pd.DataFrame(out)

def forecast(horizon=3):
    d=monthly(); y=d.revenue.astype(float).to_numpy()
    if not len(y): return pd.DataFrame()
    if len(y)>=13: pred=np.array([y[-12+i%12] for i in range(horizon)])
    else:
        w=y[-min(4,len(y)):]; level=np.median(w); trend=np.median(np.diff(w)) if len(w)>1 else 0
        pred=np.array([max(0,level+trend*(i+1)) for i in range(horizon)])
    sigma=float(np.std(np.diff(y))) if len(y)>1 else max(float(y.mean())*.1,1)
    last=pd.Period(d.month.iloc[-1],freq="M")
    return pd.DataFrame([{"period":str(last+i+1),"forecast":float(v),
      "lower":max(0,float(v-1.96*sigma*np.sqrt(i+1))),"upper":float(v+1.96*sigma*np.sqrt(i+1))}
      for i,v in enumerate(pred)])

def scenarios(budget=20000):
    # Explicit assumptions for demonstration, not estimated causal treatment effects.
    data=[("Win-back incentives",.45,.12,.32),("Delivery reliability",.65,.09,.48),("Acquisition retargeting",.35,.07,.27)]
    avg=float(regions().avg_order_value.mean())
    rows=[]
    for name,cost_frac,uplift,reach in data:
        cost=budget*cost_frac; benefit=avg*100*uplift*reach
        rows.append({"action":name,"cost":cost,"assumed_uplift":uplift,"reach":reach,
          "scenario_benefit":benefit,"net_benefit":benefit-cost,"scenario_roi":(benefit-cost)/cost})
    return pd.DataFrame(rows).sort_values("net_benefit",ascending=False)
