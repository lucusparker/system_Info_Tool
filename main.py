import psutil
import platform
from datetime import datetime

def system_info():
    print("=" * 40)
    print("🔍 SYSTEM INFORMATION")
    print("=" * 40)
    uname = platform.uname()
    print(f"System: {uname.system}")
    print(f"Node Name: {uname.node}")
    print(f"Release: {uname.release}")
    print(f"Version: {uname.version}")
    print(f"Machine: {uname.machine}")
    print(f"Processor: {uname.processor}")
    print()

def cpu_info():
    print("=" * 40)
    print("💻 CPU INFO")
    print("=" * 40)
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    print(f"CPU Usage per core: {psutil.cpu_percent(percpu=True, interval=1)}")
    print(f"Total CPU Usage: {psutil.cpu_percent()}%")
    print()

def memory_info():
    print("=" * 40)
    print("🧠 MEMORY INFO")
    print("=" * 40)
    svmem = psutil.virtual_memory()
    print(f"Total: {svmem.total / (1024 ** 3):.2f} GB")
    print(f"Available: {svmem.available / (1024 ** 3):.2f} GB")
    print(f"Used: {svmem.used / (1024 ** 3):.2f} GB")
    print(f"Percentage: {svmem.percent}%")
    print()

def disk_info():
    print("=" * 40)
    print("💾 DISK INFO")
    print("=" * 40)
    partitions = psutil.disk_partitions()
    for partition in partitions:
        print(f"Device: {partition.device}")
        print(f"  Mountpoint: {partition.mountpoint}")
        print(f"  File system type: {partition.fstype}")
        usage = psutil.disk_usage(partition.mountpoint)
        print(f"  Total Size: {usage.total / (1024 ** 3):.2f} GB")
        print(f"  Used: {usage.used / (1024 ** 3):.2f} GB")
        print(f"  Free: {usage.free / (1024 ** 3):.2f} GB")
        print(f"  Percentage: {usage.percent}%\n")

def network_info():
    print("=" * 40)
    print("🌐 NETWORK INFO")
    print("=" * 40)
    net_io = psutil.net_io_counters()
    print(f"Total Bytes Sent: {net_io.bytes_sent / (1024 ** 2):.2f} MB")
    print(f"Total Bytes Received: {net_io.bytes_recv / (1024 ** 2):.2f} MB")

if __name__ == "__main__":
    print(f"Report generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    system_info()
    cpu_info()
    memory_info()
    disk_info()
    network_info()
