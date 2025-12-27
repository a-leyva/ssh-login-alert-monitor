#!/usr/bin/env python3

import time
import re
from datetime import datetime

LOG_FILE = "/var/log/auth.log"
CHECK_INTERVAL = 30  # seconds
SEEN_EVENTS = set()

# Suspicious hours (00:00–05:00)
def is_suspicious_time(timestamp):
    try:
        t = datetime.strptime(timestamp, "%b %d %H:%M:%S")
        return t.hour < 5
    except:
        return False

def monitor_log():
    print("[*] SSH Login Alert Monitor started")
    print("[*] Monitoring:", LOG_FILE)
    print("[*] Checking every", CHECK_INTERVAL, "seconds\n")

    while True:
        try:
            with open(LOG_FILE, "r") as log:
                for line in log:
                    if line in SEEN_EVENTS:
                        continue

                    SEEN_EVENTS.add(line)

                    # Successful SSH login
                    match = re.search(
                        r"^(\w+\s+\d+\s+\d+:\d+:\d+).*Accepted .* for (\w+) from (\S+)",
                        line
                    )

                    if match:
                        timestamp, user, ip = match.groups()
                        alert = f"[ALERT] SSH login | User: {user} | IP: {ip} | Time: {timestamp}"

                        print(alert)

                        if user == "root":
                            print("[!] WARNING: Root login detected")

                        if is_suspicious_time(timestamp):
                            print("[!] WARNING: Login during suspicious hours")

                        print("-" * 60)

        except PermissionError:
            print("[ERROR] Permission denied. Run script with sudo.")
            break
        except KeyboardInterrupt:
            print("\n[*] Monitoring stopped by user")
            break

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    monitor_log()
