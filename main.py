from fastapi import FastAPI

app = FastAPI()

tasks = []

@app.get("/")
def home():
    return {"message": "My AI Backend Journey Starts Today!"}

@app.post("/add-task")
def add_task(task: str):
    tasks.append(task)
    return {"status": "Added", "all_tasks": tasks}
