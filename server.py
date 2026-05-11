from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import time
from collections import defaultdict
import threading

app = FastAPI()

LIMIT = 20  # requests
WINDOW = 60  # seconds

store  = defaultdict(list)
store_lock = threading.Lock()

@app.get("/request")
async def handle_request(request: Request):
    # log the request
    client_id = request.headers.get("X-Client-ID", "unknown")
    print(f"Received request from {client_id}, size: {len(store[client_id])} in the last {WINDOW} seconds")
    now = time.time()
    window_start = now - WINDOW

    # clean up old timestamps
    with store_lock:
        store[client_id] = [t for t in store[client_id] if t >= window_start]

        # conditions for accepting the request
        if len(store[client_id]) < LIMIT:
            store[client_id].append(now)
            return JSONResponse(content={"message": "Request accepted"}, status_code=200)
        else:
            # retry window calculation
            retry_after = int( store[client_id][0] + WINDOW - now)
            return JSONResponse(
                status_code=429,
                headers ={"Retry-After": str(retry_after)},
                content = {"status": "rejected", "client": client_id, "count": len(store[client_id])}
            )        
    