# Architecture

LangGraph runs a typed shared state through six nodes: Orchestrator, Investigation Agent, Forecasting Agent, Strategy Agent, Validation Agent and Reporting Agent. Specialist nodes call deterministic SQL/statistical functions. This design keeps numerical outputs reproducible and prevents a language model from fabricating business metrics.

The validator checks required outputs and positive scenario costs. The report explicitly distinguishes observational findings from causal proof and assumption-driven scenario benefits. Agent execution events are timestamped in a trace.

Production hardening: dedicated read-only DB user, SQL parser/AST allowlist, query timeout and row limits, authentication, rate limiting, secrets manager, monitoring and human approval for all external actions.
