
from pydantic import BaseModel
from typing import List

class UserInput(BaseModel):
    risk_level: str
    sectors: List[str]
    investment_amount: float

class ChatRequest(BaseModel):
    message: str
    user_input: UserInput
