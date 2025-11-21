from ninja import Schema
from datetime import datetime


class TaskIn(Schema):
    """Схема для вхідних даних (POST, PUT)"""
    title: str
    description: str = None
    completed: bool = False


class TaskOut(Schema):
    """Схема для вихідних даних (GET - відповідає, що повертаємо користувачеві)"""
    id: int
    title: str
    description: str = None
    completed: bool
    created_at: datetime

    class Config:
        """Конфігурація для коректної роботи з ORM-моделями Django"""
        orm_mode = True

