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


@app.post("/workouts")
def add_workout(workout : Workout):
    conn = sqlite3.connect("tracker.db")
    cursor = conn.execute("INSERT INTO workouts (sport, name, steps, distance_km, duration_mins, calories_burned, date) VALUES (?, ?, ?, ?, ?, ?, ?)", (workout.sport, workout.name, workout.steps, workout.distance_km, workout.duration_mins, workout.calories_burned, workout.date))
    conn.commit()
    conn.close()
    return {"id": cursor.lastrowid, **workout.model_dump()}
    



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




