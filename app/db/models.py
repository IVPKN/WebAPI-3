from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime, timezone
from app.db.database import Base

class ExchangeRate(Base):
    __tablename__ = "exchange_rates"

    id = Column(Integer, primary_key=True)
    usd = Column(Float, nullable=False)
    eur = Column(Float, nullable=False)
    cny = Column(Float, nullable=False)
    gbp = Column(Float, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
