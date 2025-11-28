from sqlalchemy import Column, String, Text
from .database import Base

class Room(Base):
    __tablename__ = "rooms"
    
    id = Column(String(20), primary_key=True, index=True)
    code = Column(Text)
