from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text, DateTime, func, JSON
from datetime import datetime

class Alert(SQLModel, table=True):
    __tablename__ = 'alerts'

    id: int | None = Field(default=None, primary_key=True)
    service: str = Field(nullable=False)
    alert_type: str = Field(nullable=False)
    message: str = Field(sa_column=Column(Text, nullable=False))
    status: str = Field(nullable=False)
    created_at: datetime = Field(sa_column=Column(DateTime, server_default=func.now()))

    def __repr__(self):
        return f"{self.created_at} -- {self.service}"
    
class AlertRule(SQLModel, table=True):
    __tablename__ = "alert_rules"

    id: int | None = Field(default=None, primary_key=True)

    service: str = Field(nullable=False)
    level: str = Field(nullable=False)  # ERROR, WARNING

    condition: dict = Field(sa_column=Column(JSON, nullable=False))

    threshold: int = Field(nullable=False)
    window_seconds: int = Field(nullable=False)  # time window

    created_at: datetime = Field(sa_column=Column(DateTime, server_default=func.now()))

    def __repr__(self):
        return f"{self.created_at} -- {self.service}"