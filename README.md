# CentOS8 系统日志自动化监控脚本
## 项目介绍
基于 Python3 + Linux 核心指令实现的系统错误日志监控工具，掌握 Linux 权限管理、后台进程管理及 Python 自动化开发能力。

## 核心功能
- 过滤系统日志中的 `ERROR` 关键字
- 支持 `nohup` 后台持久运行
- 遵循最小权限原则（`755` 权限配置）

## 运行方式
```bash
# 直接运行
python3 test.py

# 后台运行（关闭终端不终止）
nohup python3 test.py &
