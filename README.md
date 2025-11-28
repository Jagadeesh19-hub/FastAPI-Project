# Real-Time Pair Programming Backend (FastAPI)

A simple backend that allows:

- Room creation
- Real-time collaborative coding using WebSockets
- Mocked AI autocomplete
- MySQL (XAMPP) room storage

## How to Run

1. Start XAMPP → Start MySQL
2. Create database:
   realtime_rooms
3. Create table:
   CREATE TABLE rooms (id VARCHAR(20) PRIMARY KEY, code TEXT);
4. Install dependencies:
   pip install -r requirements.txt
5. Run server:
   uvicorn app.main:app --reload

## API Endpoints

POST /rooms → creates room
POST /autocomplete → mocked suggestion
WS /ws/{roomId} → real-time code sync
