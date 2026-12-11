import streamlit as st
import pandas as pd
import plotly.express as px
from northstar.analytics.metrics import kpis,regions,monthly,categories,anomalies,forecast,scenarios
from northstar.agents.workflow import run

st.set_page_config(page_title="NORTHSTAR",page_icon="🧭",layout="wide")
st.title("🧭 NORTHSTAR")
st.caption("Autonomous Agentic Business Intelligence & Decision Intelligence")
try:
    k=kpis(); cols=st.columns(5)
    for c,label,val in zip(cols,["Orders","Revenue","Avg order value","Cancellation","Delivery days"],
      [f"{int(k['orders']):,}",f"₹{k['revenue']:,.0f}",f"₹{k['avg_order_value']:,.0f}",f"{k['cancellation_rate']:.1%}",f"{k['avg_delivery_days']:.1f}"]): c.metric(label,val)
    a,b=st.columns(2)
    with a:
        st.plotly_chart(px.line(monthly(),x="month",y="revenue",markers=True,title="Monthly delivered revenue"),use_container_width=True)
        st.plotly_chart(px.bar(regions(),x="region",y="revenue",title="Revenue by region"),use_container_width=True)
    with b:
        st.subheader("Regional anomaly watch")
        an=anomalies()
        st.dataframe(an,use_container_width=True,hide_index=True)
        st.plotly_chart(px.pie(categories(),names="category",values="revenue",hole=.45,title="Revenue by category"),use_container_width=True)
    st.subheader("Autonomous investigation")
    q=st.text_area("Ask a business question","Why does regional performance look unusual?")
    if st.button("Run investigation",type="primary"):
        with st.spinner("Orchestrating analyst, forecasting, strategy and validation agents..."):
            st.session_state.result=run(q)
    if "result" in st.session_state:
        r=st.session_state.result
        st.markdown(r["report"])
        x,y=st.columns(2)
        x.subheader("Revenue forecast"); x.dataframe(pd.DataFrame(r["prediction"]),hide_index=True)
        y.subheader("Ranked scenarios"); y.dataframe(pd.DataFrame(r["actions"]),hide_index=True)
        st.subheader("Agent trace"); st.dataframe(pd.DataFrame(r["trace"]),hide_index=True)
        st.subheader("Validation"); st.json(r["validation"])
except Exception as e:
    st.error(f"Initialize the project first: python scripts/bootstrap.py. Details: {e}")
