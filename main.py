from typing import Optional
from fastapi import FastAPI
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Task(SQLModel, table=True):
  id: Optional[int] = Field(default=None, primary_key=True)
  title: str
  description: str = "No description"
  completed: bool = False


engine = create_engine("sqlite:///database.db")


def create_db_and_tables():
  SQLModel.metadata.create_all(engine)


app = FastAPI(on_startup=[create_db_and_tables])


@app.get("/")
def home():
    return {"message": "My AI Backend Journey Starts Today!"}

@app.post("/tasks")
def add_task(task: Task):
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)
        return task


@app.get("/tasks")
def get_all_tasks():
    with Session(engine) as session:
        saved_tasks = session.exec(select(Task)).all()
        return {"total_tasks": len(saved_tasks), "tasks": saved_tasks}


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            return {"Error": "Task not found"}
        session.delete(task)
        session.commit()
        return {"Status": "Deleted", "Removed_id": task_id}


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            return {"Error": "Task not found"}
        task.title = updated_task.title
        task.description = updated_task.description
        task.completed = updated_task.completed
        session.add(task)
        session.commit()
        session.refresh(task)
        return {"Status": "Updated", "Updated_task": task}
