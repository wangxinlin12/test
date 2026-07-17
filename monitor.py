import os
import time

import psutil


def log_system_info():
    print("--- 实验室系统监控启动 ---")
    if not os.path.exists("logs"):
        os.makedirs("logs")

    with open("logs/system_stats.txt", "a", encoding="utf-8") as f:
        cpu = psutil.cpu_percent(interval=1)
        mem = psutil.virtual_memory().percent
        log_str = f"{time.ctime()}: CPU {cpu}%, MEM {mem}%"
        f.write(log_str + "\n")
        print(f"记录成功: {log_str}")


if __name__ == "__main__":
    for _ in range(5):
        log_system_info()
        time.sleep(1)
