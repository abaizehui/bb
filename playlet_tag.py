# playlet_tag.py 短剧标签

from ascript.android.system import R
from ascript.android.system import Device
from ascript.android.screen import FindImages

# 导入HID硬件封装

from .hid_helper import HID点击, HID输入文本, HID清空输入框, 适配点击, 适配滑动
from .ks_common import 随机滑动视频, 点击首页, 返回精选页不点击, 生成随机数, 获取图片坐标, 点击搜索框, 搜索关键字, 搜索页菜单
from .resolution_common import 适配横坐标, 适配顶部纵坐标, 适配横向偏移



import random
import time

def 检测分享弹窗():
    fenxiang = 获取图片坐标("分享给朋友.png")
    if fenxiang:
        print(f"关闭弹窗")
        适配点击(生成随机数(250,800), 生成随机数(400,800))
        time.sleep(生成随机数(1, 2))
        return

    shanghua = 获取图片坐标("自动上滑.png")
    if shanghua:
        print(f"关闭弹窗")
        适配点击(生成随机数(250,800), 生成随机数(400,800))
        time.sleep(生成随机数(1, 2))
        return
    
    shezhi = 获取图片坐标("更多播放设置.png")
    if shezhi:
        print(f"关闭弹窗")
        适配点击(生成随机数(250,800), 生成随机数(400,800))
        time.sleep(生成随机数(1, 2))
        return




def 获取广告坐标():
    guanggao = FindImages.find_template(R.img("搜索页广告标识.png"), scale_range=[0.8, 1.2], confidence=0.7)
    print(f"搜索页小说广告坐标：{guanggao}")
    if guanggao:
        return guanggao
    guanggao1 = FindImages.find_template(R.img("搜索页广告标识1.png"), scale_range=[0.8, 1.2], confidence=0.7)
    print(f"搜索页小说广告1坐标：{guanggao1}")
    if guanggao1:
        return guanggao
    shipinguanggao = FindImages.find_template(R.img("搜索页视频类广告标识.png"), scale_range=[0.8, 1.2], confidence=0.7)
    print(f"搜索页短剧广告坐标：{shipinguanggao}")
    if shipinguanggao:
        return shipinguanggao
    return None

def drama_name_list(drama_raw):
    # 按 | 分割，去除每个名称前后空格，过滤空字符串
    drama_list = [item.strip() for item in drama_raw.split("|") if item.strip()]
    return drama_list

def 搜索页短剧操作(global_start_ts, global_timeout_sec):
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(1200, 1500))
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(1200, 1500))
    wait_cnt = 0
    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"【搜索短剧结束】")
            break
        time.sleep(生成随机数(2, 5))
        guanggao = 获取广告坐标()
        if guanggao:
            time.sleep(生成随机数(5, 10))
            HID点击(guanggao["center_x"] - 适配横向偏移(生成随机数(50, 100)), guanggao["center_y"])
            time.sleep(生成随机数(10, 25))
            break
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 400 + 生成随机数(-8, 8), 生成随机数(1500, 1600))
        wait_cnt +=1

        if wait_cnt > 10:
            disp = Device.display()
            w = disp.widthPixels
            h = disp.heightPixels
            # 搜索按钮 940,112,1033,172 的中心附近
            sx = 生成随机数(适配横坐标(968, w), 适配横坐标(1008, w))
            sy = 生成随机数(适配顶部纵坐标(134, h), 适配顶部纵坐标(152, h))
            print(f"---重新点击搜索按钮--- 分辨率{w}x{h} 坐标({sx},{sy})")
            HID点击(sx, sy)
            wait_cnt = 0

    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"【搜索短剧结束】")
            break
        time.sleep(生成随机数(10, 20))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(800, 1000))
        time.sleep(生成随机数(1, 2))
        检测分享弹窗()
    print("--搜索短剧标签完成--")


def 搜索页短剧(drama_name, global_timeout_sec, ksVersion):
    print(f"搜索页短剧标签启动，设定总运行时长:{global_timeout_sec}秒")
    global_start = time.time()
    time.sleep(生成随机数(5, 10))
    if not 点击首页(ksVersion):
        return False
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(2, 3))
    HID清空输入框()
    name = random.choice(drama_name_list(drama_name))
    HID输入文本(name)
    if not 点击搜索框():
        return False
    time.sleep(生成随机数(2, 3))
    if not 搜索关键字(name):
        return False
    time.sleep(生成随机数(3, 5))
    搜索页菜单("视频")
    time.sleep(生成随机数(3, 5))
    搜索页短剧操作(global_start, global_timeout_sec)
    time.sleep(生成随机数(3, 5))
    if not 返回精选页不点击():
        return False
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--搜索页短剧标签完成--")
    return True
