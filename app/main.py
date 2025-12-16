import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from app.db.database import engine, Base
from app.api.rest_rates import router
from app.nats.client import start_nats
from app.tasks.background import background_loop
from app.ws.ws_manager import ws_manager
from datetime import datetime, timezone
import json
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Currency Rates")
app.include_router(router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    asyncio.create_task(start_nats())
    asyncio.create_task(background_loop())

@app.websocket("/ws/rates")
async def ws_rates(ws: WebSocket):
    await ws_manager.connect(ws)
    await ws.send_text(json.dumps({
        "event": "connected",
        "message": "Подключение к Currency Tracker",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }))

    try:
        while True:
            msg = await ws.receive_text()
            if msg == "ping":
                await ws.send_text("ping!!!")
            elif msg == "close":
                await ws.close()
                break
    except WebSocketDisconnect:
        pass
    finally:
        await ws_manager.disconnect(ws)
