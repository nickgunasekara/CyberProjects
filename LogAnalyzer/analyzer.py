import re

log_file = "sample_log.txt"
failed_logins = []

with open(log_file, "r") as f:
    for line in f:
        if "Failed password" in line:
            failed_logins.append(line.strip())

print("Detected failed login attempts:")
for attempt in failed_logins:
    print(attempt)
