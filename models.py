from pydantic import BaseModel, Field
from typing import Optional

class Ticket(BaseModel):
    ticket_id: str
    customer_query: str
    sentiment: str

class SupportObservation(BaseModel):
    current_ticket: Optional[Ticket]
    tickets_remaining: int
    last_action_feedback: str

class SupportAction(BaseModel):
    action_type: str = Field(...)
    target_department: Optional[str] = None
    message: Optional[str] = None

class StepResult(BaseModel):
    observation: SupportObservation
    reward: float
    done: bool
    info: dict