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

@app.get("/workouts")
def get_workouts():
    return workouts


@app.get("/about")
def about():
    return {"name": "TD", "sports": ["running", "walking"]}


@app.get("/")
def home():
    return {"message": "Welcome"}



