import sqlite3
from fastapi import FastAPI
from datetime import date
from pydantic import BaseModel


app = FastAPI()

class Workout(BaseModel):
    sport: str
    name: str
    steps: int
    distance_km: float
    duration_mins: int 
    calories_burned: float
    date: date

workouts = []
@app.post("/workouts")
def add_workout(workout : Workout):
    workouts.append(workout)
    return workout



@app.get("/about")
def about():
    return {"name": "TD", "sports": ["running", "walking"]}


@app.get("/")
def home():
    return {"message": "Welcome"}


@app.get("/workouts")
def get_workouts():
    conn = sqlite3.connect("tracker.db")    #1. open database file
    conn.row_factory = sqlite3.Row           #2. keep column names
    rows = conn.execute("SELECT * FROM workouts").fetchall()   #3. run SQL, get all rows
    conn.close()                             #4. close database file
    return [dict(row) for row in rows]          #5. turn rows into dictionaries and return them




