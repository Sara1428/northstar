import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"
GENERATED=DATA/"generated"
DB_URL=os.getenv("DATABASE_URL",f"sqlite:///{DATA/'northstar.db'}")
BUDGET=float(os.getenv("NORTHSTAR_BUDGET","20000"))
