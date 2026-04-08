from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Text, DateTime, func
from datetime import datetime

class Log(SQLModel, table=True):
    __tablename__ = 'logs'

    id: int | None = Field(default=None, primary_key=True)
    service: str = Field(nullable=False)
    level: str = Field(nullable=False)
    message: str = Field(sa_column=Column(Text, nullable=False))
    timestamp: datetime = Field(sa_column=Column(DateTime, server_default=func.now()))
    created_at: datetime = Field(sa_column=Column(DateTime, server_default=func.now()))

    def __repr__(self):
        return f"{self.created_at} -- {self.service}"
    