import json
from fastapi import WebSocket

class WSManager:
    def __init__(self):
        self.clients: list[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.clients.append(ws)

    async def disconnect(self, ws: WebSocket):
        if ws in self.clients:
            self.clients.remove(ws)

    async def broadcast(self, event: dict):
        message = json.dumps(event)
        for ws in list(self.clients):
            try:
                await ws.send_text(message)
            except Exception:
                await self.disconnect(ws)

ws_manager = WSManager()
