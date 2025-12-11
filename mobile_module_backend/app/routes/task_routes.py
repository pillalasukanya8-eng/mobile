from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.task_schema import TaskCreate, TaskUpdate
from app.services.task_service import get_tasks, create_task, update_task
from app.core.database import get_db

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get("/{user_id}")
def list_tasks(user_id: int, db: Session = Depends(get_db)):
    return get_tasks(user_id, db)

@router.post("/")
def create_new_task(data: TaskCreate, db: Session = Depends(get_db)):
    return create_task(data, db)

@router.put("/{task_id}")
def update_existing_task(task_id: int, data: TaskUpdate, db: Session = Depends(get_db)):
    return update_task(task_id, data, db)
