from fastapi import FastAPI

app = FastAPI()

@app.get("/about")
def about():
    return {"name": "TD", "sports": ["running", "walking"]}


@app.get("/")
def home():
    return {"message": "Welcome"}