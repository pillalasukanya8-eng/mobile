from pydantic import BaseModel

class AlertRuleCreate(BaseModel):
    rule_name: str
    condition: dict
    created_by: int | None

class AlertRuleRead(AlertRuleCreate):
    id: int
    active: bool

    class Config:
        from_attributes = True
