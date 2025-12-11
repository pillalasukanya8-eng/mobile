from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task_schema import TaskCreate, TaskUpdate
from app.utils.response import success

def get_tasks(user_id: int, db: Session):
    tasks = db.query(Task).filter(Task.assigned_to == user_id).all()
    return success("Task list", tasks)

def create_task(data: TaskCreate, db: Session):
    new_task = Task(
        title=data.title,
        description=data.description,
        assigned_to=data.assigned_to,
        status=data.status,
        due_date=data.due_date
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return success("Task created", new_task)

def update_task(task_id: int, data: TaskUpdate, db: Session):
    task = db.query(Task).filter(Task.id == task_id).first()
    task.status = data.status
    db.commit()
    return success("Task updated", task)
