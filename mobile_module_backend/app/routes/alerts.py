from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.alert import Alert
from app.schemas.alert import AlertCreate, AlertRead

router = APIRouter(prefix="/alerts", tags=["Alerts"])


# ➤ CREATE ALERT
@router.post("/", response_model=AlertRead)
def create_alert(payload: AlertCreate, db: Session = Depends(get_db)):
    new_alert = Alert(
        employee_id=payload.employee_id,
        type=payload.type,
        message=payload.message,
        status="pending"
    )

    db.add(new_alert)
    db.commit()            # ✔ NO await
    db.refresh(new_alert)  # ✔ NO await

    return new_alert


# ➤ GET ALL ALERTS
@router.get("/", response_model=list[AlertRead])
def get_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).all()
    return alerts


# ➤ GET ALERT BY ID
@router.get("/{alert_id}", response_model=AlertRead)
def get_alert(alert_id: int, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert


# ➤ DELETE ALERT
@router.delete("/{alert_id}")
def delete_alert(alert_id: int, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    db.delete(alert)
    db.commit()

    return {"message": "Alert deleted successfully"}
@router.post("/send/{alert_id}")
def send_alert(alert_id: int, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    alert.status = "sent"
    db.commit()
    db.refresh(alert)

    return {"message": "Alert marked as sent", "alert": alert}
@router.post("/trigger", response_model=AlertRead)
def trigger_alert(payload: AlertCreate, db: Session = Depends(get_db)):
    new_alert = Alert(
        employee_id=payload.employee_id,
        type=payload.type,
        message=payload.message,
        status="sent"
    )
    db.add(new_alert)
    db.commit()
    db.refresh(new_alert)

    return new_alert
