# hid_helper.py
from ascript.android.system import R
from ascript.android.screen import FindImages
from ascript.android.system import Device
from .resolution_common import 取分辨率, 适配区域, 适配点, 适配横屏点

import time
import random

ble = None
esp32_loaded = False
is_reconnecting = False # 重连锁，防止并发重连


def 生成随机数(min_val, max_val):
    return round(random.randint(min_val, max_val), 2)


def 获取图片坐标(name):
    wait_cnt = 0
    while wait_cnt < 3:
        res = FindImages.find_template(R.img(name), rect=适配区域(308, 1994, 778, 2300), confidence=0.7, scale_range=[0.9, 1.1])
        print(f"获取图片坐标--名字：{name}--坐标：{res}")
        if res:
            return res
        wait_cnt +=1
        time.sleep(1)
    return None

def 设置连接模式(mode):
    """兼容旧调用 设置连接模式("蓝牙")"""
    global ble, esp32_loaded
    mode = mode.strip()
    print(f"收到连接模式参数[{mode}]，固定启用蓝牙HID")
    if not esp32_loaded:
        from ascript.android import plug
        plug.load("esp32")
        esp32_loaded = True
    if ble is None:
        from esp32 import BleDevice
        ble = BleDevice()
    print("蓝牙HID设备初始化完成")

def 是否蓝牙已连接():
    global ble
    if ble is None:
        return False
    # 插件原生 is_conncted
    for _ in range(2):
        if not ble.is_conncted():
            return False
        time.sleep(0.05)
    return True

def 蓝牙重连(try_times=3):
    global ble, is_reconnecting
    if ble is None:
        return False
    if is_reconnecting:
        print("已有蓝牙重连进行中，等待本次重连结束")
        while is_reconnecting:
            time.sleep(0.5)
        return 是否蓝牙已连接()
    is_reconnecting = True
    success = False
    try:
        for i in range(try_times):
            print(f"蓝牙重连 第{i+1}次尝试")
            ble.re_connect()
            wait_cnt = 0
            while wait_cnt < 30:
                if 是否蓝牙已连接():
                    print("蓝牙重连成功")
                    success = True
                    break
                wait_cnt +=1
                time.sleep(0.5)
            if success:
                break
            time.sleep(1)
        if not success:
            print("蓝牙重连全部失败")
    finally:
        is_reconnecting = False
    return success

def 确保蓝牙可用(动作名):
    """每个 HID 步骤执行前检测连接。重连过程中不跳过，连上后再继续本步"""
    global ble
    if ble is None:
        print(f"蓝牙对象未初始化 {动作名}")
        return False
    while True:
        while is_reconnecting:
            print(f"蓝牙正在重连，{动作名}等待连接完成")
            time.sleep(0.5)
        if 是否蓝牙已连接():
            return True
        print(f"蓝牙断开，执行重连 {动作名}")
        蓝牙重连()
        if 是否蓝牙已连接():
            return True
        print(f"【{动作名}】重连未成功，继续等待")
        time.sleep(生成随机数(2, 3))

def HID点击(x, y, dur=None):
    global ble
    if not 确保蓝牙可用("HID点击"):
        return False
    try:
        if dur is None:
            ble.click(x, y)
        else:
            ble.click(x, y, dur)
        print(f"【点击】:{x},{y}")
        return True
    except Exception as e:
        print(f"【HID点击异常】{str(e)}")
        return False


def HID滑动(x1, y1, x2, y2, dur=None):
    global ble
    # 按下、抬起都必须是 0。大于 0 时手指先停在画面上，快手会当成按压弹出菜单
    # 匀速从第一下就开始移动，避免开头加速太慢，同样会触发长按
    down_dur = 0
    up_dur = 0
    easing_mode = 2
    easing_power = 2
    report_interval = 10
    dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    if dur is None:
        # 140～240ms 太快，20ms 一个点只能发出几个报文，路程走不完，快手不翻页
        # 整屏上滑用 300～380ms，短滑用 180～260ms
        if dist >= 800:
            dur = 生成随机数(300, 380)
        else:
            dur = 生成随机数(180, 260)
    else:
        dur = int(max(220, dur * random.uniform(0.96, 1.04)))
    ox1, oy1, ox2, oy2 = x1, y1, x2, y2
    x1 = max(0, int(x1 + 生成随机数(-6, 6)))
    y1 = max(0, int(y1 + 生成随机数(-6, 6)))
    x2 = max(0, int(x2 + 生成随机数(-8, 8)))
    y2 = max(0, int(y2 + 生成随机数(-8, 8)))
    moved = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    if dist > 0 and moved < dist * 0.8:
        x1, y1, x2, y2 = int(ox1), int(oy1), int(ox2), int(oy2)
    if not 确保蓝牙可用("HID滑动"):
        return False
    try:
        ble.slide(
            x1, y1, x2, y2,
            dur=dur,
            down_dur=down_dur,
            up_dur=up_dur,
            easing_mode=easing_mode,
            easing_power=easing_power,
            report_interval=report_interval)
        return True
    except Exception as e:
        print(f"【HID滑动异常】{str(e)}")
        return False



def 适配点击(x, y, dur=None, 打印=True):
    w, h = 取分辨率()
    x2, y2 = 适配点(x, y, w, h)
    if 打印:
        print(f"坐标适配 分辨率{w}x{h} 参考({x},{y}) 点击({x2},{y2})")
    if dur is None:
        HID点击(x2, y2)
    else:
        HID点击(x2, y2, dur)


def 适配滑动(x1, y1, x2, y2, dur=None):
    w, h = 取分辨率()
    a, b = 适配点(x1, y1, w, h)
    c, d = 适配点(x2, y2, w, h)
    HID滑动(a, b, c, d, dur)


def 适配横屏点击(x, y, dur=None):
    w, h = 取分辨率()
    x2, y2 = 适配横屏点(x, y, w, h)
    print(f"横屏坐标适配 分辨率{w}x{h} 参考({x},{y}) 点击({x2},{y2})")
    if dur is None:
        HID点击(x2, y2)
    else:
        HID点击(x2, y2, dur)


def 适配横屏滑动(x1, y1, x2, y2, dur=None):
    w, h = 取分辨率()
    a, b = 适配横屏点(x1, y1, w, h)
    c, d = 适配横屏点(x2, y2, w, h)
    print(f"横屏滑动适配 分辨率{w}x{h} 参考({x1},{y1})->({x2},{y2}) 实际({a},{b})->({c},{d})")
    HID滑动(a, b, c, d, dur)


def HID返回():
    global ble
    if not 确保蓝牙可用("HID返回"):
        return False
    try:
        ble.back()
        return True
    except Exception as e:
        print(f"【HID蓝牙返回异常】{str(e)}")
        return False


def HID清理后台():
    print("---清理后台---")
    brand = Device.brand()
    print(f"brand:{brand}")
    global ble
    if not 确保蓝牙可用("HID清理后台"):
        return False
    try:
        ble.home()
        print("---点击home---")
        time.sleep(1)
        print("---点击home---")
        ble.home()
        time.sleep(1)
        print("---点击任务栏---")
        ble.recent()
        time.sleep(1)
    except Exception as e:
        print(f"【HID蓝牙清理后台异常】{str(e)}")

    res = None
    if brand == 'HUAWEI':
        huawei = 获取图片坐标("华为清理后台.png")
        if huawei:
            time.sleep(1)
            return HID点击(huawei["center_x"], huawei["center_y"])
        huawei1 = 获取图片坐标("华为清理后台1.png")
        if huawei1:
            time.sleep(1)
            return HID点击(huawei1["center_x"], huawei1["center_y"])
        huawei2 = 获取图片坐标("华为清理后台2.png")
        if huawei2:
            time.sleep(1)
            return HID点击(huawei2["center_x"], huawei2["center_y"])
        huawei3 = 获取图片坐标("华为清理后台3.png")
        if huawei3:
            time.sleep(1)
            return HID点击(huawei3["center_x"], huawei3["center_y"])
        time.sleep(生成随机数(2,2))
        x, y = 适配点(540, 2123)
        return HID点击(x, y)

    if brand == 'Hinova':
        nova = 获取图片坐标("NOVA清理后台.png")
        if nova:
            time.sleep(1)
            return HID点击(nova["center_x"], nova["center_y"])
        nova1 = 获取图片坐标("NOVA清理后台1.png")
        if nova1:
            time.sleep(1)
            return HID点击(nova1["center_x"], nova1["center_y"])

        time.sleep(生成随机数(2,2))
        x, y = 适配点(614, 2407)
        return HID点击(x, y)

    if brand == 'Redmi':
        time.sleep(生成随机数(2,3))
        x, y = 适配点(537, 2186)
        return HID点击(x, y)

    if brand == 'vivo':
        vivo = 获取图片坐标('vivo清理后台.png')
        if vivo:
            return HID点击(vivo["center_x"], vivo["center_y"])

    if brand == 'OPPO':
        time.sleep(生成随机数(2,2))
        x, y = 适配点(539, 2177)
        return HID点击(x, y)

    if not res:
        return False
    time.sleep(生成随机数(2,2))
    return HID点击(res["center_x"], res["center_y"])

def HID输入文本(text, retry=5):
    """仅写入剪贴板并校验；只在输入框激活状态调用"""
    from airscript.system import Clipboard
    for _ in range(retry):
        if not 确保蓝牙可用("HID输入文本"):
            return False
        Clipboard.put(text)
        time.sleep(2)
        cur_cb = Clipboard.get()
        if cur_cb == text:
            print(f"[HID输入文本]:{text}")
            time.sleep(生成随机数(2,2))
            return True
        time.sleep(生成随机数(2,2))
    return False

def HID粘贴():
    global ble
    if not 确保蓝牙可用("HID粘贴"):
        return False
    try:
        ble.paste()
        time.sleep(生成随机数(1,2))
        return True
    except Exception as e:
        print(f"【HID粘贴异常】{str(e)}")
        return False

def HID清空输入框():
    """仅HID硬件清空，无系统action.clear"""
    global ble
    if not 确保蓝牙可用("HID清空输入框"):
        return False
    try:
        ble.clear()
    except Exception as e:
        print(f"【HID清空输入框异常】{str(e)}")
        return False
    time.sleep(1)
    return True
