import psutil

def check_cpu_threshold():
    cpu_threshold = int(input("Enter cpu threshold "))
    current_cpu = psutil.cpu_percent(interval=2)
    print(f"Current cpu state {current_cpu}")
    if current_cpu > cpu_threshold:
        print("CPU Alert. Email sent...")
    else:
        print("CPU is in safe state")

check_cpu_threshold()