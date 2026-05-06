
from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/data")
def get_data():
    with open("data/processed/report.json") as f:
        return json.load(f)
