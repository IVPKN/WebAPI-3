from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.db.database import SessionLocal
from app.db.models import ExchangeRate
from app.schemas.rates import RateIn, RateOut
from app.nats.client import publish
from app.tasks.background import run_once

router = APIRouter()

@router.get("/rates", response_model=list[RateOut])
async def get_rates():
    async with SessionLocal() as db:
        res = await db.execute(select(ExchangeRate))
        return res.scalars().all()

@router.get("/rates/{id}", response_model=RateOut)
async def get_rate(rid: int):
    async with SessionLocal() as db:
        rate = await db.get(ExchangeRate, rid)
        if not rate:
            raise HTTPException(404)
        return rate

@router.post("/rates", response_model=RateOut)
async def create_rate(data: RateIn):
    async with SessionLocal() as db:
        rate = ExchangeRate(**data.dict())
        db.add(rate)
        await db.commit()
        await db.refresh(rate)

    await publish({
        "type": "rate.created",
        "id": rate.id,
        "data": data.dict(),
    })
    return rate

@router.patch("/rates/{id}", response_model=RateOut)
async def update_rate(rid: int, data: RateIn):
    async with SessionLocal() as db:
        rate = await db.get(ExchangeRate, rid)
        if not rate:
            raise HTTPException(404)
        for k, v in data.dict().items():
            setattr(rate, k, v)
        await db.commit()
        await db.refresh(rate)

    await publish({
        "type": "rate.updated",
        "id": rid,
        "data": data.dict(),
    })
    return rate

@router.delete("/rates/{id}")
async def delete_rate(rid: int):
    async with SessionLocal() as db:
        rate = await db.get(ExchangeRate, rid)
        if not rate:
            raise HTTPException(404)
        await db.delete(rate)
        await db.commit()

    await publish({
        "type": "rate.deleted",
        "id": rid,
    })
    return {"status": "deleted"}

@router.post("/tasks/run")
async def run_task():
    await run_once()
    return {"status": "started"}
