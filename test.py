#!/usr/bin/env python3
import os
import time

# 日志路径 & 错误日志输出目录
LOG_PATH = "/var/log/messages"  # CentOS8 系统日志默认路径
ERROR_LOG_DIR = "./logs"

def monitor_error_logs():
    # 确保日志目录存在
    if not os.path.exists(ERROR_LOG_DIR):
        os.makedirs(ERROR_LOG_DIR)
    
    # 实时读取日志，过滤 ERROR 关键字
    with open(LOG_PATH, "r") as f:
        # 跳到文件末尾,只监控新日志
        f.seek(0, os.SEEK_END)
        while True:
            line = f.readline()
            if line:
                if "ERROR" in line.upper():
                    print(f"[发现错误日志] {time.strftime('%Y-%m-%d %H:%M:%S')}")
                    print(line.strip())
                    # 写入错误日志文件
                    with open(f"{ERROR_LOG_DIR}/error_logs_{time.strftime('%Y%m%d')}.log", "a") as err_f:
                        err_f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {line.strip()}\n")
            time.sleep(1)

if __name__ == "__main__":
    print("开始监控 CentOS8 系统错误日志...")
    monitor_error_logs()
