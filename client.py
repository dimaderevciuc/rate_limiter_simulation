import requests
import threading
import time
from visualizer import result, lock

# simulation of a client sending requests
def run_client(client_id, interval):
    start_time = time.time()
    retry_count = 0

    while True:
        try:
            response = requests.get(
                "http://127.0.0.1:8000/request",
                headers={"X-Client-ID": client_id}
            )
            timestamp = time.time() - start_time
            
            # safely update the result
            with lock:

                 # backoff logic implementation
                if retry_count >= 3:
                    retry_after = int(response.headers.get("Retry-After", 5))
                    print(f"Client {client_id} is backing off for {retry_after} seconds after {retry_count} retries")
                    retry_count = 0

                if response.status_code == 200:
                    result[client_id]["allowed"].append(timestamp)
                else:
                    result[client_id]["rejected"].append(timestamp)
                    retry_count += 1

            if retry_after > 0:
                time.sleep(retry_after)
                retry_after = 0
                
        except Exception as e:
            print(f"Client {client_id} error: {e}")

        time.sleep(interval)

# list of clients with request intervals
clients = [
    ("client_1", 5.0),
    ("client_2", 5.0),
    ("client_3", 5.0),
    ("client_4", 2.0),
    ("client_5", 2.0),
    ("client_6", 0.5),
    ("client_7", 0.5)
]

# start of all clients
def start_clients():
    threads = []
    for client_id, interval in clients:
        t = threading.Thread(target=run_client, args=(client_id, interval), daemon=True)
        threads.append(t)
        t.start()