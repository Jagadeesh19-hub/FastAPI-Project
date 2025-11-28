from ..database import SessionLocal
from ..models import Room

class RoomService:

    @staticmethod
    def create_room():
        import uuid
        room_id = str(uuid.uuid4())[:8]

        db = SessionLocal()
        room = Room(id=room_id, code="")
        db.add(room)
        db.commit()
        db.close()

        return room_id

    @staticmethod
    def update_room_code(room_id, code):
        db = SessionLocal()
        room = db.query(Room).filter(Room.id == room_id).first()
        if room:
            room.code = code
            db.commit()
        db.close()

    @staticmethod
    def get_room_code(room_id):
        db = SessionLocal()
        room = db.query(Room).filter(Room.id == room_id).first()
        db.close()
        return room.code if room else ""
