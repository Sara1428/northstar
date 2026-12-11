import pandas as pd
from northstar.analytics.metrics import anomalies
from northstar.agents.workflow import run
if __name__=="__main__":
    truth=pd.read_csv("data/generated/ground_truth.csv")
    detected=set(anomalies().region) if len(anomalies()) else set()
    expected=set(truth.region)
    tp=len(detected&expected); fp=len(detected-expected); fn=len(expected-detected)
    result=run("Investigate regional performance.")
    print({"expected":sorted(expected),"detected":sorted(detected),
      "precision":tp/(tp+fp) if tp+fp else 0,"recall":tp/(tp+fn) if tp+fn else 0,
      "agent_steps":len(result["trace"]),"validation":result["validation"]})
