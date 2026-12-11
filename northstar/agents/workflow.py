from typing import TypedDict
from datetime import datetime,timezone
from langgraph.graph import StateGraph,END
from northstar.analytics.metrics import kpis,regions,categories,anomalies,forecast,scenarios

class State(TypedDict,total=False):
    question:str; plan:list; findings:dict; prediction:list; actions:list
    validation:dict; report:str; trace:list

def event(s,agent,detail):
    s.setdefault("trace",[]).append({"time":datetime.now(timezone.utc).isoformat(),"agent":agent,"detail":detail})
    return s

def plan(s):
    s["plan"]=["investigate KPIs","segment regional/category performance","forecast","rank interventions","validate","report"]
    return event(s,"Orchestrator",{"plan":s["plan"],"question":s["question"]})

def investigate(s):
    s["findings"]={"kpis":kpis(),"regions":regions().to_dict("records"),
      "categories":categories().to_dict("records"),"anomalies":anomalies().to_dict("records")}
    return event(s,"Investigation Agent",{"evidence_groups":list(s["findings"])})

def predict(s):
    s["prediction"]=forecast().to_dict("records")
    return event(s,"Forecasting Agent",{"horizon":len(s["prediction"])})

def strategize(s):
    s["actions"]=scenarios().to_dict("records")
    return event(s,"Strategy Agent",{"scenarios":len(s["actions"]),"note":"Assumption-driven scenarios"})

def validate(s):
    errors=[]
    if not s.get("findings"): errors.append("Missing analytical findings")
    if not s.get("prediction"): errors.append("Missing forecast")
    if any(x["cost"]<=0 for x in s.get("actions",[])): errors.append("Invalid scenario cost")
    s["validation"]={"passed":not errors,"errors":errors,
      "caveats":["Observational patterns do not prove causation.","Scenario uplift is illustrative, not a measured treatment effect."]}
    return event(s,"Validation Agent",s["validation"])

def report(s):
    k=s["findings"]["kpis"]; best=s["actions"][0]
    s["report"]=(f"# NORTHSTAR Executive Report\n\n**Question:** {s['question']}\n\n"
      f"## Business snapshot\n- Orders: {int(k['orders']):,}\n- Delivered revenue: {k['revenue']:,.2f}\n"
      f"- Average order value: {k['avg_order_value']:,.2f}\n- Cancellation rate: {k['cancellation_rate']:.1%}\n"
      f"- Average delivery: {k['avg_delivery_days']:.1f} days\n\n"
      f"## Highest-ranked scenario\n**{best['action']}**\n\nScenario net benefit: {best['net_benefit']:,.2f}; "
      f"scenario ROI: {best['scenario_roi']:.1%}. These are assumption-driven estimates.\n\n"
      f"## Validation\nPassed: {s['validation']['passed']}\n\n"
      + "\n".join("- "+x for x in s["validation"]["caveats"]))
    return event(s,"Reporting Agent",{"report_chars":len(s["report"])})

def build():
    g=StateGraph(State)
    for n,f in [("planner",plan),("investigator",investigate),("forecaster",predict),("strategist",strategize),("validator",validate),("reporter",report)]: g.add_node(n,f)
    g.set_entry_point("planner"); g.add_edge("planner","investigator"); g.add_edge("investigator","forecaster")
    g.add_edge("forecaster","strategist"); g.add_edge("strategist","validator"); g.add_edge("validator","reporter"); g.add_edge("reporter",END)
    return g.compile()

def run(question):
    return build().invoke({"question":question,"trace":[]})
