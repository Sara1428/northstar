from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from northstar.analytics.metrics import kpis,regions,forecast
from northstar.agents.workflow import run
app=FastAPI(title="NORTHSTAR API",version="1.0")
class Ask(BaseModel): question:str=Field(min_length=5,max_length=500)
@app.get("/health")
def health(): return {"status":"ok"}
@app.get("/kpis")
def get_kpis(): return kpis()
@app.get("/regions")
def get_regions(): return regions().to_dict("records")
@app.get("/forecast")
def get_forecast(): return forecast().to_dict("records")
@app.post("/investigate")
def investigate(req:Ask):
    try:
        s=run(req.question)
        return {k:s[k] for k in ["report","findings","prediction","actions","validation","trace"]}
    except Exception as e: raise HTTPException(500,str(e))
