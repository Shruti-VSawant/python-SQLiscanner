from datetime import datetime

LOG_FILE = "scan.log"

def log_message(message):
    with open(LOG_FILE, "a") as file:
        file.write(
            f"[{datetime.now()}] {message}\n"
        )