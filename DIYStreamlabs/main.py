from fastapi import FastAPI, Request, BackgroundTasks, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi import Response
from starlette.responses import StreamingResponse
import asyncio
import json
from typing import List

app = FastAPI()

# simple pub-sub: queue of asyncio.Queue for each client
clients: List[asyncio.Queue] = []

@app.get("/", response_class=HTMLResponse)
async def index():
    html = open("static/index.html", "r", encoding="utf-8").read()
    return HTMLResponse(html)

@app.post("/send")
async def send_message(message: str = Form(...)):
    # publish to all connected clients
    data = {"message": message}
    for q in list(clients):
        await q.put(data)
    return {"status": "ok", "sent": message}

@app.get("/events")
async def events(request: Request):
    """
    Server-Sent Events endpoint. Keeps connection open and yields events as JSON.
    Cleans up when client disconnects.
    """
    q: asyncio.Queue = asyncio.Queue()
    clients.append(q)

    async def event_generator():
        try:
            while True:
                # if client disconnects, stop
                if await request.is_disconnected():
                    break
                try:
                    data = await asyncio.wait_for(q.get(), timeout=15.0)
                    payload = f"data: {json.dumps(data)}\n\n"
                    yield payload.encode("utf-8")
                except asyncio.TimeoutError:
                    # send a comment to keep connection alive
                    yield b": keep-alive\n\n"
        finally:
            # cleanup
            try:
                clients.remove(q)
            except ValueError:
                pass

    return StreamingResponse(event_generator(), media_type="text/event-stream")

# serve static
app.mount("/static", StaticFiles(directory="static"), name="static")
