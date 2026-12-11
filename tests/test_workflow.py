from northstar.analytics.metrics import kpis,regions
from northstar.agents.workflow import run
def test_data_loaded():
    assert kpis()["orders"]>0
    assert set(regions().region)=={"North","South","East","West"}
def test_agent_workflow():
    r=run("Why did performance change?")
    assert r["validation"]["passed"]
    assert len(r["trace"])==6
    assert r["report"].startswith("# NORTHSTAR")
