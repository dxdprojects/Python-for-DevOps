import psutil
def check_system_health():
    
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage("/").percent

    try:
        cpu_threshold = int(input("Enter cpu threshold "))
        memory_threshold = int(input("Enter memory threshold "))
        disk_threshold = int(input("Enter disk threshold "))
    except ValueError:
        print("Please input valid integers for threshold")
        return

    print("System Health Report")

    if cpu_usage > cpu_threshold:
        print(f"CPU : {cpu_usage} -> WARNING (above {cpu_threshold}%)")
    else:
        print(f"CPU : {cpu_usage} -> Healthy")

    if memory_usage > memory_threshold:
        print(f"Memory: {memory_usage} -> WARNING (above {memory_threshold}%)")
    else:
        print(f"Memory: {memory_usage} -> Healthy")

    if disk_usage > disk_threshold:
        print(f"Disk: {disk_usage} -> WARNING (above {disk_threshold}%)")
    else:
        print(f"Disk: {disk_usage} -> Healthy")

check_system_health()