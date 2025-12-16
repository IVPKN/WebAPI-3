import asyncio
from sqlalchemy import select
from app.db.database import SessionLocal
from app.db.models import ExchangeRate
from app.services.cbr import fetch_cbr
from app.nats.client import publish

def rates_changed(old: ExchangeRate, new: dict) -> bool:
    return any(
        abs(getattr(old, cur.lower()) - new[cur]) > 0.0001
        for cur in ("USD", "EUR", "CNY", "GBP")
    )

async def run_once():
    rates = await fetch_cbr()

    async with SessionLocal() as db:
        res = await db.execute(
            select(ExchangeRate)
            .order_by(ExchangeRate.id.desc())
            .limit(1)
        )
        last = res.scalar_one_or_none()

        if last and not rates_changed(last, rates):
            return

        rate = ExchangeRate(
            usd=rates["USD"],
            eur=rates["EUR"],
            cny=rates["CNY"],
            gbp=rates["GBP"],
        )
        db.add(rate)
        await db.commit()
        await db.refresh(rate)

    await publish({
        "event": "rates_updated",
        "message": "Курс валют обновлён",
        "source": "background_task",
        "item_id": rate.id,
        "data": rates,
        "timestamp": rate.created_at.isoformat(),
    })

async def background_loop():
    while True:
        await asyncio.sleep(10)
        await run_once()
