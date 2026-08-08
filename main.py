from fastapi import FastAPI, HTTPException

app = FastAPI()

# In-memory database
tasks = [
    {"id": 1, "title": "Learn AI concept", "done": True},
    {"id": 2, "title": "Build project", "done": True},
    {"id": 3, "title": "Push project to GitHub", "done": False},
    {"id": 4, "title": "Update Linkedin", "done": False}
]


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )