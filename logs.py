#logs.py : It records all the logs that has occured in the system to logs.txt


import datetime

LOG_FILE = "logs.txt" #adds logs to log.txt

def log_action(event, actor="system", message=""):
    actor   = str(actor).replace("\n", "").replace("\r", "")[:64]
    message = str(message).replace("\n", "").replace("\r", "")[:256]

    timestamp = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    entry     = f"{timestamp} | {event} | {actor} | {message}\n"

    with open(LOG_FILE, "a") as f:
        f.write(entry)

    print(f"  [{event}] {actor} - {message}")
