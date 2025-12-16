from pydantic import BaseModel
from datetime import datetime

class RateIn(BaseModel):
    usd: float
    eur: float
    cny: float
    gbp: float

class RateOut(RateIn):
    id: int
    created_at: datetime
