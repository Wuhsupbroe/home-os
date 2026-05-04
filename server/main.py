import asyncio
import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import List

import database
import voice
import home_assistant

app = FastAPI(title="Home OS API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast_state(self):
        todos = await database.get_todos()
        state = {
            "type": "state_update",
            "todos": todos,
            "widgets": {
                "weather": {"temp": 72, "condition": "Sunny"},
                "time": "10:42 AM",
                "water": 4
            }
        }
        for connection in self.active_connections:
            try:
                await connection.send_json(state)
            except:
                pass

manager = ConnectionManager()

@app.on_event("startup")
async def startup_event():
    await database.init_db()
    # TODO: Setup APScheduler for periodic API refreshes (weather, health)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    await manager.broadcast_state()
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            action = payload.get("action")
            
            if action == "toggle_todo":
                await database.toggle_todo(payload.get("id"))
                await manager.broadcast_state()
            
            elif action == "toggle_light":
                await home_assistant.toggle_light(payload.get("entity_id"))
                await manager.broadcast_state()

            elif action == "voice_command":
                # Simulated voice text from the ESP32 (if it transcribed text locally)
                # If ESP32 sends audio bytes, this endpoint would accept binary instead.
                text = payload.get("text", "")
                context = await database.get_chat_history(limit=5)
                await database.add_chat("user", text)
                
                # Query LLM
                response = await voice.query_llm(text, context)
                await database.add_chat("assistant", response)
                
                await websocket.send_json({"type": "chat_response", "text": response})
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/api/todos")
async def get_todos():
    return await database.get_todos()

@app.post("/api/todos")
async def add_todo(task: str):
    await database.add_todo(task)
    await manager.broadcast_state()
    return {"status": "success"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
