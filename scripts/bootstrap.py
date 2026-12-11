from northstar.data.generate import generate
from northstar.data.etl import ingest
from northstar.agents.workflow import run
if __name__=="__main__":
    print("Generating data..."); generate()
    print("Validating and loading..."); ingest()
    print("Running smoke test...")
    result=run("Investigate business health and recommend actions.")
    print(result["report"]); print("Workflow ready.")
