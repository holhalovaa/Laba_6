from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI()

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class Task(TaskCreate):
    id: int

tasks_db = []
next_id = 1

@app.get("/")
def read_root():
    return {"message": "API для управления задачами"}

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks_db

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks_db:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Задача не найдена")

@app.post("/tasks", response_model=Task)
def create_task(task_data: TaskCreate):
    global next_id
    task = Task(
        id=next_id,
        title=task_data.title,
        description=task_data.description,
        completed=task_data.completed
    )
    tasks_db.append(task)
    next_id += 1
    return task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskCreate):
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db[i] = Task(
                id=task_id,
                title=updated_task.title,
                description=updated_task.description,
                completed=updated_task.completed
            )
            return tasks_db[i]
    raise HTTPException(status_code=404, detail="Задача не найдена")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            del tasks_db[i]
            return {"message": "Задача удалена"}
    raise HTTPException(status_code=404, detail="Задача не найдена")

if __name__ == "__main__":
    print("Сервер задач запущен!")
    print("Swagger: http://127.0.0.1:8001/docs")
    print("Задачи: http://127.0.0.1:8001/tasks")
    uvicorn.run(app, host="127.0.0.1", port=8001)