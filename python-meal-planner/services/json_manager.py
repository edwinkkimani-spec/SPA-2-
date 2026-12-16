import json
from pathlib import Path

DB_FILE=Path(__file__).resolve().parent.parent/"db.json"


def loadData():
    if not DB_FILE.exists() or DB_FILE.stat().st_size == 0:
        return{
            "users":[],
    "mealPlans":[],
    "recipes":[]
        }
    with DB_FILE.open("r", encoding="utf-8") as file:
      return json.load(file)

def saveData(data):
    with DB_FILE.open("w", encoding="utf-8") as file:
        json.dump(data,file,indent=4)