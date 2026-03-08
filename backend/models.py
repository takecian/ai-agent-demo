from typing import List, Optional
from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[dict]] = None

class ChatResponse(BaseModel):
    message: str
    escalated: bool = False

class Order(BaseModel):
    order_id: str
    item: str
    amount: float
    status: str
    shipping_status: str

class RefundEligibility(BaseModel):
    eligible: bool
    reason: Optional[str] = None

class RefundRequest(BaseModel):
    order_id: str
    reason: str

class RefundResponse(BaseModel):
    success: bool
    message: str
