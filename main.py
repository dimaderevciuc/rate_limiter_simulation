import threading
import uvicorn
import time
from client import start_clients
from visualizer import start_visualization

def start_server():
    uvicorn.run("server:app", host="127.0.0.1", port=8000, log_level = "warning")

if __name__ == "__main__":
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    time.sleep(2)

    clients_thread = threading.Thread(target=start_clients, daemon=True)
    clients_thread.start()
    
    start_visualization()