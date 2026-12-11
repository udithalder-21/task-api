from fastapi import FastAPI
from pydantic import BaseModel

class Task(BaseModel):
    title: str
    description: str = "No description"
    completed: bool = False

app = FastAPI()

tasks = []

@app.get("/")
def home():
    return {"message": "My AI Backend Journey Starts Today!"}

@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task.model_dump())
    return {"status": "Added", "all_tasks": tasks}

@app.get("/tasks")
def get_all_tasks():
    return {"No of Tasks": len(tasks), "Tasks": tasks}

@app.delete("/tasks/{task_index}")
def delete_task(task_index: int):
    if task_index < 0 or task_index >= len(tasks):
        return {"Error": "Task not found"}
    removed_task = tasks.pop(task_index)
    return {"Status": "Deleted", "Removed": removed_task, "Remaining_tasks": tasks}

@app.put("/tasks/{task_index}")
def updated_task(task_index: int, updated_task: Task):
    if task_index < 0 or task_index >= len(tasks):
        return {"Error": "task not found"}
    tasks[task_index] = updated_task.model_dump()
    return {"Status": "Updated", "Updated_task": tasks, "Remaining_tasks": tasks}