import psutil
import time

def check_system():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print(f"CPU Usage: {cpu}%")
    print(f"RAM Usage: {ram}%")
    print(f"Disk Usage: {disk}%")
    print("------------------------")

    if cpu > 80:
        print(" High CPU Usage Alert!")

    if ram > 80:
        print("High RAM Usage Alert!")

    if disk > 80:
        print("High Disk Usage Alert!")

while True:
    check_system()
    time.sleep(5)
