from ascript.android.system import R
from ascript.android.screen import Ocr
from ascript.android.screen import FindImages
from ascript.android.system import Device
from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID清空输入框, HID粘贴
from .ks_common import 随机滑动视频, 点击首页, 返回精选页, 返回精选页不点击, 生成随机数, 适配点击, 适配滑动, 获取图片坐标, 点击搜索框, 搜索关键字, 搜索页菜单坐标,搜索页菜单, 检测推荐页弹窗


import random
import re
import time
import json

MAX_BACK_RETURN_PAGE = 12
MAX_RETRY_CLICK_SEARCH = 8
MAX_SLIDE_MENU = 5
OCR_CONFIDENCE_HIGH = 0.9
OCR_CONFIDENCE_MID = 0.8
IMG_CONFIDENCE = 0.9

def 概率(name, rate=10):
    hit = random.randint(1, 100) <= rate
    print(f"{name},是否命中:{hit}")
    return hit


def 视频点赞():
    res = 获取图片坐标("视频点赞.png")
    if res:
        time.sleep(1)
        HID点击(res["center_x"], res["center_y"])
        print("---视频点赞---")

def 视频收藏():
    res = 获取图片坐标("视频收藏.png")
    if res:
        time.sleep(1)
        HID点击(res["center_x"], res["center_y"])
        print("---视频收藏---")

def 搜索页观看视频(global_start_ts, global_timeout_sec):
    适配点击(生成随机数(200, 300), 生成随机数(700, 800))
    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"【搜索页观看视频结束】")
            break
        print("---观看搜索页视频---")
        time.sleep(生成随机数(15, 20))
        if 概率("视频点赞"):
            视频点赞()
        time.sleep(生成随机数(10, 20))
        if 概率("视频收藏"):
            视频收藏()
        time.sleep(生成随机数(15, 20))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(1000, 1200))
    print("搜索页观看视频完毕")

def 搜索视频标签(name, run_time_sec: int, ksVersion):
    print(f"搜索视频标签启动，设定总时长:{run_time_sec}s")
    global_start = time.time()
    time.sleep(生成随机数(10, 20))
    点击首页(ksVersion)
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(2, 3))
    HID清空输入框()
    HID输入文本(name, retry=2)
    time.sleep(生成随机数(2, 3))
    点击搜索框()
    time.sleep(生成随机数(2, 3))
    #等待系统剪贴板弹窗完全消散
    搜索关键字(name)
    time.sleep(生成随机数(3, 5))
    搜索页菜单("视频")
    time.sleep(生成随机数(3, 5))
    搜索页观看视频(global_start, run_time_sec)
    time.sleep(生成随机数(3, 5))
    返回精选页不点击()
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--养视频标签完成--")
    return True

