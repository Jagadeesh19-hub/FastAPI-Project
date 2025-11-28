from fastapi import APIRouter
from ..services.room_service import RoomService

router = APIRouter()

@router.post("/rooms")
def create_room():
    room_id = RoomService.create_room()
    return {"roomId": room_id}
