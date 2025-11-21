from ninja import Router, Schema, Query
from typing import List
from django.shortcuts import get_object_or_404

from tasks.models import Task
from tasks.schemas import TaskOut, TaskIn

router = Router()


@router.post("/", response=TaskOut)
def create_task(request, payload: TaskIn):
    """Створення задачі (POST)"""
    task = Task.objects.create(**payload.dict())
    return task


@router.get("/", response=List[TaskOut])
def list_tasks(request, completed: bool = None):
    """Отримання списку задач (GET)"""
    if completed is not None:
        return Task.objects.filter(completed=completed)
    return Task.objects.all()


@router.get("/{task_id}", response=TaskOut)
def get_task(request, task_id: int):
    """Отримання однієї задачі за ID (GET)"""
    task = get_object_or_404(Task, id=task_id)
    return task


@router.put("/{task_id}", response=TaskOut)
def update_task(request, task_id: int, payload: TaskIn):
    """Оновлення задачі (PUT/PATCH)"""
    task = get_object_or_404(Task, id=task_id)

    for attr, value in payload.dict().items():
        if value is not None:
            setattr(task, attr, value)

    task.save()
    return task


@router.delete("/{task_id}")
def delete_task(request, task_id: int):
    """Видалення задачі (DELETE)"""
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return {"success": True}
