from fastapi import FastAPI
from fastapi.responses import JSONResponse, Response


app = FastAPI()

# In-memory database
tasks = [
    {"id": 1, "title": "Learn AI concept", "done": True},
    {"id": 2, "title": "Build project", "done": True},
    {"id": 3, "title": "Push project to GitHub", "done": False},
    {"id": 4, "title": "Update Linkedin", "done": False}

]


# GET - Read all tasks
@app.get("/tasks")
def get_tasks():
    return tasks

# GET - Read one task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )

# POST - Create a task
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

# PUT - Update a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, data: dict):

    # Find the task
    for task in tasks:
        if task["id"] == task_id:

            # Check if body is empty
            if not data:
                return JSONResponse(
                    status_code=400,
                    content={"error": "Request body cannot be empty"}
                )

            # Check for invalid fields
            if any(key not in ["title", "done"] for key in data):
                return JSONResponse(
                    status_code=400,
                    content={"error": "Only title and done are allowed"}
                )

            # Validate title if provided
            if "title" in data:
                if not isinstance(data["title"], str) or not data["title"].strip():
                    return JSONResponse(
                        status_code=400,
                        content={"error": "Title cannot be empty"}
                    )

                task["title"] = data["title"].strip()

            # Validate done if provided
            if "done" in data:
                if not isinstance(data["done"], bool):
                    return JSONResponse(
                        status_code=400,
                        content={"error": "Done must be true or false"}
                    )

                task["done"] = data["done"]

            return task

    # Task doesn't exist
    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )


# DELETE - Delete a task
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )