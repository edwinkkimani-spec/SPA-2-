import json
from pathlib import Path

DB_fILE=Path(__file__).resolve().parent.parent/"db.josn"


def loadData():
    if not DB_FILE.exists() or DB_fILE.stat().st_size == 0:
        return{
            "users":[],
    "mealPlans":[],
    "recipes":[]
        }