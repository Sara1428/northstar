# NORTHSTAR: Agentic Business Intelligence

A runnable end-to-end decision-intelligence application. It generates reproducible marketplace data, loads it into SQLite, computes KPIs and anomalies, forecasts revenue, ranks transparent business scenarios, and runs an auditable multi-agent workflow using LangGraph.

## Run locally
Python 3.11 recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/bootstrap.py
streamlit run app.py
```

API: `uvicorn northstar.api:app --reload` then open `/docs`.

The default data is synthetic and contains a planted West-region incident. This makes the project reproducible and testable offline. Optional real dataset: [Olist Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). See `docs/DATA.md`. Olist is distributed under CC BY-NC-SA 4.0; verify terms and attribution before reuse.

## Features
- Data generation, validation, ETL and indexed SQLite storage.
- SQL-backed KPIs, regional/category analysis and robust anomaly screening.
- Revenue forecasting with a transparent baseline and uncertainty bands.
- Customer segment analytics and ROI scenario ranking.
- LangGraph stateful workflow: orchestrator, analyst, forecaster, strategist, validator, reporter.
- Traceable agent execution, FastAPI endpoints, Streamlit dashboard, tests and Docker.
- No API key required. Core numeric outputs are deterministic; no LLM is allowed to invent metrics.

## Evaluate
`pytest -q` and `python scripts/run_benchmark.py`.

## Important limitations
Synthetic data is not real customer evidence. Scenario uplift is illustrative, not a causal estimate. Forecasts need backtesting on real business data. Recommendations are decision support only and require human approval before action. Production SQL should additionally use a dedicated read-only DB role, statement timeout, row limits and authentication.
