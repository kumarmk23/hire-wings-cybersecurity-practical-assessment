import csv

failed_logins = {}

with open("login_logs.csv", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["status"] == "failure":
            ip = row["ip_address"]
            failed_logins[ip] = failed_logins.get(ip, 0) + 1

print("IP addresses with more than 10 failed logins:")
for ip, count in failed_logins.items():
    if count > 10:
        print(ip, count)
