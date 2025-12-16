import json
from typing import Optional
from nats.aio.client import Client as NATS
from nats.aio.msg import Msg
from app.ws.ws_manager import ws_manager

nats_client: Optional[NATS] = None

async def start_nats():
    global nats_client
    nats_client = NATS()
    await nats_client.connect("nats://127.0.0.1:4222")
    await nats_client.subscribe("rates.updates", cb=on_message)
    print("NATS connected")

async def publish(event: dict):
    if nats_client:
        await nats_client.publish(
            "rates.updates",
            json.dumps(event).encode()
        )

async def on_message(msg: Msg):
    event = json.loads(msg.data.decode())
    print("NATS received:", event)
    await ws_manager.broadcast(event)
