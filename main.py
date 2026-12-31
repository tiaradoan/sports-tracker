import sqlite3
from fastapi import FastAPI, HTTPException
from datetime import date
from pydantic import BaseModel, Field





app = FastAPI()

class Workout(BaseModel):
    sport: str
    name: str
    steps: int = Field (ge=0)
    distance_km: float = Field (ge=0)
    duration_mins: int = Field (ge=0)
    calories_burned: float = Field (ge=0)
    date: date
    user_id: int


@app.post("/workouts")
def add_workout(workout : Workout):
    conn = sqlite3.connect("tracker.db")
    cursor = conn.execute("INSERT INTO workouts (sport, name, steps, distance_km, duration_mins, calories_burned, date, user_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", (workout.sport, workout.name, workout.steps, workout.distance_km, workout.duration_mins, workout.calories_burned, workout.date, workout.user_id))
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


@app.get("/workouts/{workout_id}")
def get_workout(workout_id: int):
    conn = sqlite3.connect("tracker.db")
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM workouts WHERE id = ?", (workout_id,)).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    return dict(row)


@app.delete("/workouts/{workout_id}")
def delete_workout(workout_id: int):
    conn = sqlite3.connect("tracker.db")
    cursor = conn.execute("DELETE FROM workouts WHERE id = ?", (workout_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Workout not found")
    return {"message": "Workout deleted"}

@app.put("/workouts/{workout_id}")
def update_workout(workout_id: int, workout: Workout):
    conn = sqlite3.connect("tracker.db")
    cursor = conn.execute("UPDATE workouts SET sport = ?, name = ?, steps = ?, distance_km = ?, duration_mins = ?, calories_burned = ?, date = ?, user_id = ? WHERE id = ?", (workout.sport, workout.name, workout.steps, workout.distance_km, workout.duration_mins, workout.calories_burned, workout.date, workout.user_id, workout_id))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Workout not found")
    return {"id": workout_id, **workout.model_dump()}


@app.get("/stats")
def get_stats():
    conn = sqlite3.connect("tracker.db")
    conn.row_factory = sqlite3.Row

    #1.totals: one row
    totals = conn.execute(
        "SELECT COUNT(*) AS total_walks, SUM(steps) AS total_steps FROM workouts").fetchone()

    #2.best day: one row
    best_day = conn.execute(
        "SELECT date, SUM(steps) AS steps FROM workouts "
        "GROUP BY date ORDER BY SUM(steps) DESC LIMIT 1").fetchone()

    #3.days that hit 10000 steps: many rows
    goal_days = conn.execute(
        "SELECT date, SUM(steps) AS steps FROM workouts " 
        "GROUP BY date HAVING SUM(steps) >= 10000").fetchall()
    conn.close()

    return {
        "total_walks": totals["total_walks"],
        "total_steps": totals["total_steps"],
        "best_day": dict(best_day) if best_day else None,
        "goal_days": [dict(row) for row in goal_days],
    }

@app.get("/stats/daily")
def get_daily_stats():
    conn = sqlite3.connect("tracker.db")
    conn.row_factory = sqlite3.Row
    total = conn.execute("SELECT date, SUM(steps) AS steps, COUNT(*) AS walks FROM workouts GROUP BY date ORDER BY date").fetchall()
    conn.close()
    return [dict(row) for row in total]


@app.get("/leaderboard")
def get_leaderboard():
    conn = sqlite3.connect("tracker.db")
    conn.row_factory = sqlite3.Row
    leaderboard = conn.execute(
        "SELECT users.name AS name, SUM(steps) AS total_steps "
        "FROM workouts JOIN users ON workouts.user_id = users.id "
        "GROUP BY users.name "
        "ORDER BY SUM(steps) DESC").fetchall()
    conn.close()
    return [dict(row) for row in leaderboard]












