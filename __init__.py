#系统资源
from ascript.android.ui import WebWindow
from ascript.android.system import Device
from ascript.android.system import R
from .business_run import 执行业务流程
from .hid_helper import 设置连接模式

import json
import time
import random
import threading

# 全局配置变量
g_config = None
g_flow_lock = threading.Lock()

def randomArea(min, max):
    return random.randint(min, max)

def tunnel(key: str, value: str):
    global g_config
    if key != "receive_config":
        return

    if not g_flow_lock.acquire(blocking=False):
        print("已有业务流程运行中，忽略重复配置")
        return

    try:
        g_config = json.loads(value)
        connectMode = g_config['connectMode']
        # 设置HID模式 蓝牙/OTG
        设置连接模式(connectMode)
        # 交给专门文件执行业务
        执行业务流程(g_config)
    except Exception as e:
        print("解析配置异常：", e)
    finally:
        g_flow_lock.release()
        print("业务流程已结束，可接受下一次启动")

# 获取屏幕像素
disp = Device.display()
w_px = disp.widthPixels
h_px = disp.heightPixels

# 关键：传入 tunnel=tunnel
w = WebWindow(R.ui('form.html'), tunnel=tunnel)
#传入设备真实像素，自动适配任意分辨率手机
w.size(w_px, h_px)   # 传入int像素
w.mode(-1)
w.show()

