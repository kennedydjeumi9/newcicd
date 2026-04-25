import os
import platform
import shutil

def get_system_info():
    print("=" * 40)
    print("   SYSTEM HEALTH MONITOR")
    print("=" * 40)
    print(f"Hostname:   {platform.node()}")
    print(f"OS:         {platform.system()} {platform.release()}")
    print(f"Python:     {platform.python_version()}")

    total, used, free = shutil.disk_usage("/")
    print(f"Disk Total: {total // (2**30)} GB")
    print(f"Disk Used:  {used // (2**30)} GB")
    print(f"Disk Free:  {free // (2**30)} GB")

    load1, load5, load15 = os.getloadavg()
    print(f"CPU Load:   1m={load1:.2f}  5m={load5:.2f}  15m={load15:.2f}")

    print("=" * 40)

if __name__ == "__main__":
    get_system_info()
