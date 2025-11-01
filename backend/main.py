from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo completo com ID (usado internamente)
class Task(BaseModel):
    id: int
    title: str
    done: bool

# Modelo de entrada (sem ID, usado no POST)
class TaskInput(BaseModel):
    title: str
    done: bool

tasks: List[Task] = []
counter = 1

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def create_task(task_input: TaskInput):
    global counter
    new_task = Task(id=counter, title=task_input.title, done=task_input.done)
    counter += 1
    tasks.append(new_task)
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated: TaskInput):
    for task in tasks:
        if task.id == task_id:
            task.title = updated.title
            task.done = updated.done
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks
    tasks = [task for task in tasks if task.id != task_id]
    return {"message": "Task deleted"}