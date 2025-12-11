from fastapi import FastAPI
from app.core.database import Base, engine
from app.routes import (
    auth_routes,
    task_routes,
    activity_routes,
    dashboard_routes,
    notification_routes,
    productivity_routes,
    alerts        # ✅ your real file name
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_routes.router)
app.include_router(task_routes.router)
app.include_router(activity_routes.router)
app.include_router(productivity_routes.router)
app.include_router(dashboard_routes.router)
app.include_router(notification_routes.router)
app.include_router(alerts.router)   # ✅ use alerts, not alert
