from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

# In-memory database
tasks = [
    {"id": 1, "title": "Learn AI concept", "done": True},
    {"id": 2, "title": "Build project", "done": True},
    {"id": 3, "title": "Push project to GitHub", "done": False},
    {"id": 4, "title": "Update Linkedin", "done": False}

]


class TaskCreate(BaseModel):
    title: str


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )


@app.post("/tasks", status_code=201)
def create_task(data: dict):
    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return JSONResponse(
            status_code=400,
            content={"error": "Title is required and cannot be empty"}
        )

    next_id = max([task["id"] for task in tasks], default=0) + 1

    new_task = {
        "id": next_id,
        "title": title.strip(),
        "done": False
    }

    tasks.append(new_task)

    return new_task