import requests
import threading
import time
from visualizer import result, lock

def run_client(client_id, interval):
    start_time = time.time()

    while True:
        try:
            response = requests.get(
                "http://127.0.0.1:8000/request",
                headers={"X-Client-ID": client_id}
            )
            timestamp = time.time() - start_time

            with lock:
                if response.status_code == 200:
                    result[client_id]["allowed"].append(timestamp)
                else:
                    result[client_id]["rejected"].append(timestamp)
        
        except Exception as e:
            print(f"Client {client_id} error: {e}")

        time.sleep(interval)

clients = [
    ("client_1", 5.0),
    ("client_2", 5.0),
    ("client_3", 5.0),
    ("client_4", 2.0),
    ("client_5", 2.0),
    ("client_6", 0.5),
    ("client_7", 0.5)
]

def start_clients():
    threads = []
    for client_id, interval in clients:
        t = threading.Thread(target=run_client, args=(client_id, interval), daemon=True)
        threads.append(t)
        t.start()