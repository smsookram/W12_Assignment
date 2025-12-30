from fastapi import APIRouter, status
from uuid import uuid4
from typing import List

from schemas.task import TaskCreate, TaskResponse

router = APIRouter(prefix="/tasks", tags=["tasks"])

tasks = []

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    new_task = {
        "id": str(uuid4()),
        "title": task.title,
        "completed": False
    }
    tasks.append(new_task)
    return new_task


@router.get("/", response_model=List[TaskResponse])
def list_tasks(skip: int = 0, limit: int = 10):
    return tasks[skip: skip + limit]
