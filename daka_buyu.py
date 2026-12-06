# 导入系统资源模块
from ascript.android.system import R
# 导入图色检索模块
from ascript.android import screen

#导入设备
from ascript.android.system import Device
#系统资源
from ascript.android import system
from ascript.android.screen import Ocr

import cv2
from ascript.android.system import R
from ascript.android.screen.gp_tasks import CvFontLib
from ascript.android.screen import FindImages
from ascript.android.ui import Dialog
from ascript.android.system import KeyValue # 将数据存储在本地
from ascript.android.ui import WebWindow
from .hid_helper import HID点击,HID滑动,HID清理后台,HID输入文本,HID粘贴,HID清空输入框
from .ks_common import 适配横屏区域, 适配横屏点击, 适配横屏滑动, 适配横屏点

import random
import cv2
import re
import time
import json

def 捕鱼大咖启动(global_timeout_sec,duihuanma=''):
    #KeyValue.remove('zidong_button')
    KeyValue.remove('duihuanmaFlag')
    # 1. 获取起始时间戳
    global_start_ts = time.time()
    start_daka()
    if 登录()==False:
        print("不登录")
        time.sleep(10)
        nums= 0
        # 3. 循环判断当前时间是否达到结束时间
        while True:
            print("弹窗处理")
            弹窗处理(6)
            快速开始()
            print("快速开始")
            #zidong=KeyValue.get('zidong_button',False)
            #print("zidong",zidong)
            #if zidong==False:
            自动()
            弹窗处理(2)
            print("弹窗处理")
            duihuan=KeyValue.get('duihuanmaFlag',False)
            if duihuan==False:
                兑换码(duihuanma)
            捕鱼()
            nums=nums+1
            if nums % 4 == 0:
                活动处理()
            current_time = time.time()
            # 如果当前时间大于等于结束时间，则退出循环并返回
            if time.time() - global_start_ts >= global_timeout_sec:
                print("捕鱼大咖结束")
                return

def 活动处理():
    弹窗关闭()

#开始游戏按钮
def start_daka():
    游戏资源加载等待(3)
    资源下载提示()
    下载资源等待(2)
    res = FindImages.find_template(R.img("../daka/kaishi_button_lele.png"))
    if res:
        print(res["center_x"], res["center_y"])
        文字点击("完整下载")
        time.sleep(1)
        文字点击("确定")
        下载资源等待(10)
        HID点击(res["center_x"], res["center_y"])

def 资源下载提示():
    res = Ocr.paddleocr(pattern=r"资源下载提示")
    if res:
        文字点击("取消")

def 下载资源等待(val):
    while True:
        res = Ocr.paddleocr(pattern=r"正在为您更新游戏资源")
        if res:
            print("下载资源等待中")
            time.sleep(val)
        else:
            print("下载资源完成")
            break

def 游戏资源加载等待(val):
    while True:
        res = Ocr.paddleocr(pattern=r"游戏资源加载中")
        if res:
            print("游戏资源加载中")
            time.sleep(val)
        else:
            print("游戏资源加载完成")
            break

#检测登录
def 登录():
    res = FindImages.find_template(R.img("../daka/登录.png"), rect=适配横屏区域(629, 165, 1819, 918))
    if res:
        print("需要登陆")
        return True
    else:
        print("不需要登陆")
        return False

def 弹窗处理(sums):
    print("开始循环")
    nums = 0
    while (nums <sums):
        #弹窗领取()
        弹窗关闭()
        任意位置点击()
        nums = nums + 1
    print("结束循环")

def 弹窗关闭():
    time.sleep(1)
    fruits = ['../daka/关闭.png', '../daka/关闭2.png', '../daka/关闭3.png', '../daka/关闭4.png', '../daka/关闭5.png', '../daka/关闭6.png', '../daka/关闭7.png', '../daka/关闭8.png']
    for index in range(len(fruits)):
        res = FindImages.find_template(R.img(fruits[index]))
        if res:
            print("弹窗关闭：",res["center_x"], res["center_y"], res["confidence"])
            HID点击(res["center_x"], res["center_y"])
            time.sleep(1)

def 移出房间():
    res = Ocr.paddleocr(pattern=r"移出房间")
    if res:
        for r in res:
            print("移出房间：", r)
            文字点击("确定")
            time.sleep(5)
            首页()

def 任意位置点击():
    res = Ocr.paddleocr(pattern=r"点击任意位置继续")
    if res:
        for r in res:
            HID点击(r.center_x, r.center_y)

def 快速开始():
    res = Ocr.paddleocr(rect=适配横屏区域(1537, 820, 2398, 1080), pattern=r"快速开始")
    if res:
        for r in res:
            首页()
            print("文字点击:",r)
            HID点击(r.center_x, r.center_y)
            time.sleep(4)
            弹窗处理(2)
    else:
        res2 = FindImages.find_template(R.img("../daka/快速开始.png"))
        if res2:
            print("快速开始",res2["center_x"], res2["center_y"], res2["confidence"])
            HID点击(res2["center_x"], res2["center_y"])
            time.sleep(4)
            弹窗处理(2)


def 自动():
    res2 = FindImages.find_template(R.img("../daka/自动.png"))
    if res2:
        print("自动",res2["center_x"], res2["center_y"], res2["confidence"])
        HID点击(res2["center_x"], res2["center_y"])
        #文字点击("自动开火")
        使用道具()
        调整炮()
        #KeyValue.save('zidong_button',True)
        return
    res1 = FindImages.find_template(R.img("../daka/自动1.png"))
    if res1:
        print("自动",res1["center_x"], res1["center_y"], res1["confidence"])
        HID点击(res1["center_x"], res1["center_y"])
        #文字点击("自动开火")
        使用道具()
        调整炮()
        #KeyValue.save('zidong_button',True)
        return


def 调整炮():
    time.sleep(2)
    res = FindImages.find_template(R.img("../daka/调整炮.png"))
    if res:
        time.sleep(2)
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        time.sleep(1)
        res2 = FindImages.find_template(R.img("../daka/升炮.png"), ori=7)
        if res2:
            HID点击(res2["center_x"], res2["center_y"])
            time.sleep(2)
            文字点击("领取")


def 捕鱼():
   文字点击范围("前往渔场",[815,779,1512,1072])
   弹窗处理(2)
   使用道具()
   文字点击("任务完成")
   time.sleep(2)
   文字点击("任务完成")
   time.sleep(2)
   文字点击("升级")
   文字点击范围("前往渔场",[815,779,1512,1072])
   调整炮()
   弹窗处理(2)
   使用道具()
   time.sleep(2)
   文字点击("任务完成")
   time.sleep(2)
   文字点击("升级")
   文字点击范围("前往渔场",[815,779,1512,1072])


def 使用道具():
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    print(f"---使用道具--- 分辨率{w}x{h}")
    # 横屏 2400x1080。图片为空则直接点；有图片且识别到则不点
    points = (
        (1052, 997, 5000, "../daka/锁定钻石.png"),
        (1144, 997, None, "../daka/冰冻钻石.png"),
        (1244, 997, None, "../daka/召唤钻石.png"),
        (1350, 997, 5000, None),
    )
    for x, y, dur, img in points:
        rx, ry = 适配横屏点(x, y, w, h)
        if img:
            res = FindImages.find_template(R.img(img), rect=适配横屏区域(920, 913, 1520, 1080), confidence=0.9)
            if res:
                print(f"---道具不足不点击---{img}")
                continue
        time.sleep(2)
        if dur is None:
            HID点击(rx, ry)
        else:
            HID点击(rx, ry, dur)


def 文字点击(val):
    time.sleep(1)
    res = Ocr.paddleocr(pattern=r""+val+"")
    print(f"---文字点击识别---val:{val},res:{res}")
    if res:
        for r in res:
            time.sleep(1)
            print(f"文字点击：",r)
            HID点击(r.center_x, r.center_y)
            time.sleep(1)
            if val=="立即前往":
                time.sleep(1)
                返回()


def 文字点击范围(val,val2):
    time.sleep(1)
    res = Ocr.paddleocr(rect=适配横屏区域(val2[0], val2[1], val2[2], val2[3]), pattern=r""+val+"")
    print(f"---文字点击范围识别---val:{val},res:{res}")
    if res:
        for r in res:
            time.sleep(1)
            print("文字点击:",r)
            HID点击(r.center_x, r.center_y)
            time.sleep(1)
            if val=="前往渔场":
                time.sleep(10)
                下载资源等待(10)
                time.sleep(5)
                返回()


def 兑换码(val=''):
    if val:
        nums = 0
        while (nums <6):
            time.sleep(1)
            res = FindImages.find_template(R.img("../daka/精彩活动.png"))
            if res:
                print("精彩活动",res["center_x"], res["center_y"], res["confidence"])
                HID点击(res["center_x"], res["center_y"])
                time.sleep(1)
                文字点击范围("福利",[77,92,323,977])
                文字点击范围("兑换码",[320,109,614,904])
                输入兑换码(val)
                弹窗关闭()
                break
            nums=nums+1

def 输入兑换码(val):
    time.sleep(1)
    res = Ocr.paddleocr(pattern=r"请输入兑换码")
    if res:
        for r in res:
            print("文字点击:",r)
            vals=val.split(',')
            for index in range(len(vals)):
                time.sleep(1)
                HID点击(r.center_x, r.center_y)
                time.sleep(1)
                HID清空输入框()
                HID输入文本(vals[index])
                HID粘贴()
                文字点击("确定")
                文字点击范围("确认",[1126,143,2072,983])
                time.sleep(1)
                res2 = Ocr.paddleocr(rect=适配横屏区域(488, 205, 2079, 861), pattern=r"兑换次数已达上限")
                print(f"res2:{res2}")
                if res2:
                    KeyValue.save('duihuanmaFlag',True)
                    return
                适配横屏点击(913, 893)
                time.sleep(1)
                HID点击(r.center_x, r.center_y)
        KeyValue.save('duihuanmaFlag',True)

def 返回():
    time.sleep(6)
    res = FindImages.find_template(R.img("../daka/返回.png"), rect=适配横屏区域(110, 6, 423, 761))
    if res:
        print("返回",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        文字点击("回大厅")
        time.sleep(3)
        首页()

def 首页():
    弹窗处理(5)
    time.sleep(1)
    #红点活动()
    弹窗关闭()
    nums = 0
    while (nums <6):
        time.sleep(1)
        适配横屏滑动(396, 490, 2041, 490, 3000)
        nums = nums + 1
    time.sleep(3)
    适配横屏点击(1135, 554)
    time.sleep(4)