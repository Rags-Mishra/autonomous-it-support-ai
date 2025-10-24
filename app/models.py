from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class Ticket(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    text: str
    source: Optional[str] = "web"
    user_email: Optional[str] = None
    intent: Optional[str] = None
    confidence: Optional[float] = 0.0
    status: str = "new"
    ai_summary: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


# Pydantic model for request
class TicketCreate(SQLModel):
    text: str
    user_email: Optional[str] = None
    source: Optional[str] = "web"


class TicketRead(SQLModel):
    id: int
    text: str
    source: Optional[str]
    user_email: Optional[str]
    intent: Optional[str]
    confidence: Optional[float]
    status: str
    ai_summary: Optional[str]
    created_at: datetime