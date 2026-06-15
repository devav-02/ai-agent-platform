from fastapi import FastAPI
from Database.db import get_all_trials

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "FIT-LIFE Gym Admin Dashboard"
    }


@app.get("/trials")
def show_trials():

    trials = get_all_trials()

    return {
        "total_trials": len(trials),
        "data": trials
    }