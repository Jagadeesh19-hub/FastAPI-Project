from fastapi import FastAPI, WebSocket
from app.routers import rooms, autocomplete
from app.websocket.ws_manager import ConnectionManager
from app.services.room_service import RoomService

app = FastAPI()
manager = ConnectionManager()

app.include_router(rooms.router)
app.include_router(autocomplete.router)

@app.websocket("/ws/{room_id}")
async def websocket_endpoint(websocket: WebSocket, room_id: str):
    await manager.connect(room_id, websocket)

    try:
        while True:
            data = await websocket.receive_text()
            RoomService.update_room_code(room_id, data)
            await manager.broadcast(room_id, data)

    except Exception:
        manager.disconnect(room_id, websocket)
