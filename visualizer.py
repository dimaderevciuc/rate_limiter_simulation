import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import defaultdict
import threading

lock = threading.Lock()

result  = defaultdict(lambda: {"allowed": [], "rejected": []})

# visualization of the results
def start_visualization():
    fig, ax = plt.subplots()

    # updating the plot every second
    def update(frame):
        ax.clear()
        with lock:
            for key, data in sorted(result.items()):
                allowed = data["allowed"]
                rejected = data["rejected"]
                ax.scatter(allowed, [key] * len(allowed), color='green', label='Allowed', marker='o')
                ax.scatter(rejected, [key] * len(rejected), color='red', label='Rejected', marker='x')

        ax.set_xlabel('Time (seconds)')
        ax.set_ylabel('Client Id')
        ax.set_title('Rate Limiter')

    ani = animation.FuncAnimation(fig, update, interval=1000)
    plt.show()