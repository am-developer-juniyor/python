import psutil
import time
import os
from datetime import datetime

def format_bytes(size):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"

previous = psutil.net_io_counters()

print("=" * 50)
print("         NETWORK TRAFFIC MONITOR")
print("=" * 50)

try:
    while True:
        time.sleep(1)

        current = psutil.net_io_counters()

        upload = current.bytes_sent - previous.bytes_sent
        download = current.bytes_recv - previous.bytes_recv

        print("\033[H\033[J", end="")

        print("NETWORK MONITOR")
        print("-" * 50)
        print("Time:", datetime.now().strftime("%H:%M:%S"))

        print("\n--- REAL-TIME SPEED ---")
        print("Download:", format_bytes(download) + "/s")
        print("Upload:  ", format_bytes(upload) + "/s")

        print("\n--- TOTAL TRAFFIC ---")
        print("Downloaded:", format_bytes(current.bytes_recv))
        print("Uploaded:  ", format_bytes(current.bytes_sent))

        print("\nPress CTRL+C to exit")

        previous = current

except KeyboardInterrupt:
    print("\nMonitor stopped.")
