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

@app.get("/tasks")
def get_all_tasks():
    return {"No of Tasks": len(tasks), "Tasks": tasks}

@app.delete("/tasks/{task_index}")
def delete_task(task_index: int):
    if task_index < 0 or task_index >= len(tasks):
        return {"Error": "Task not found"}
    removed_task = tasks.pop(task_index)
    return {"Status": "Deleted", "Removed": removed_task, "Remaining_tasks": tasks}