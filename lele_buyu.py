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
from .ks_common import 适配横屏区域, 适配横屏点击, 适配横屏滑动

import random
import cv2
import re
import time
import json

def 乐乐捕鱼启动(global_timeout_sec,duihuanma=''):
    KeyValue.remove('zidong_button')
    KeyValue.remove('duihuanmaFlag')
    # 1. 获取起始时间戳
    global_start_ts = time.time()
    start_lele()
    用户协议()
    if 登录()==False:
        print("不登录")
        time.sleep(10)
        nums= 0
        # 3. 循环判断当前时间是否达到结束时间
        while True:
            print("弹窗处理")
            弹窗处理(2)
            print("快速开始")
            快速开始()
            zidong=KeyValue.get('zidong_button',False)
            if zidong==False:
                print("自动")
                自动()
            print("弹窗处理")
            弹窗处理(2)
            duihuan=KeyValue.get('duihuanmaFlag',False)
            if duihuan==False:
                print("兑换码")
                兑换码(duihuanma)
            print("捕鱼")
            捕鱼()
            nums=nums+1
            if nums % 4 == 0:
                print("活动处理")
                活动处理()
            current_time = time.time()
            # 如果当前时间大于等于结束时间，则退出循环并返回
            if time.time() - global_start_ts >= global_timeout_sec:
                print("乐乐捕鱼结束")
                return

#开始游戏按钮
def start_lele():
    time.sleep(5)
    隐私政策()
    下载资源等待()
    res = FindImages.find_template(R.img("../lele/kaishi_button_lele.png"))
    if res:
        print(res["center_x"], res["center_y"])
        文字点击("完整下载")
        time.sleep(1)
        下载资源等待2()
        文字点击("确定")
        HID点击(res["center_x"], res["center_y"])

def 下载资源等待():
    while True:
        res = Ocr.paddleocr(pattern=r"正在下载资源")
        if res:
            time.sleep(2)
        else:
            break

def 下载资源等待2():
    while True:
        res = Ocr.paddleocr(pattern=r"正在为您下载资源")
        if res:
            print("下载资源等待中")
            time.sleep(10)
        else:
            print("下载资源完成")
            break

def 用户协议():
    time.sleep(1)
    resTan = FindImages.find_template(R.img("../lele/协议.png"), rect=适配横屏区域(616, 234, 1822, 793))
    if resTan:
        res = FindImages.find_template(R.img("../lele/勾选.png"))
        if res:
            print("勾选协议坐标：",res["center_x"], res["center_y"], res["confidence"])
            HID点击(res["center_x"], res["center_y"])
            time.sleep(1)
            resTong = FindImages.find_template(R.img("../lele/同意.png"), rect=适配横屏区域(620, 240, 1815, 765))
            if resTong:
                print("同意坐标：",resTong["center_x"], resTong["center_y"], resTong["confidence"])
                HID点击(resTong["center_x"], resTong["center_y"])
                time.sleep(1)

def 隐私政策():
    time.sleep(1)
    resTan = FindImages.find_template(R.img("../lele/隐私.png"), rect=适配横屏区域(616, 234, 1822, 793))
    if resTan:
        res = FindImages.find_template(R.img("../lele/勾选2.png"))
        if res:
            print("勾选协议坐标：",res["center_x"], res["center_y"], res["confidence"])
            HID点击(res["center_x"], res["center_y"])
            time.sleep(1)
            resTong = FindImages.find_template(R.img("../lele/同意2.png"), rect=适配横屏区域(620, 161, 1815, 889))
            if resTong:
                print("同意坐标：",resTong["center_x"], resTong["center_y"], resTong["confidence"])
                HID点击(resTong["center_x"], resTong["center_y"])
                time.sleep(3)

#检测登录
def 登录():
    res = FindImages.find_template(R.img("../lele/登录.png"), rect=适配横屏区域(629, 165, 1819, 918))
    if res:
        print("需要登陆")
        return True
    else:
        print("不需要登陆")
        return False

def 弹窗处理(sums):
    nums = 0
    while (nums <sums):
        弹窗领取()
        弹窗关闭()
        任意位置点击()
        nums = nums + 1

def 弹窗关闭():
    time.sleep(1)
    fruits = ['../lele/关闭.png', '../lele/关闭2.png', '../lele/关闭3.png', '../lele/关闭6.png', '../lele/关闭7.png', '../lele/关闭8.png']
    for index in range(len(fruits)):
        res = FindImages.find_template(R.img(fruits[index]))
        if res:
            print("弹窗关闭：",res["center_x"], res["center_y"], res["confidence"])
            HID点击(res["center_x"], res["center_y"])
            time.sleep(1)

def 弹窗领取():
    time.sleep(1)
    fruits = ['../lele/领取.png']
    for index in range(len(fruits)):
        res = FindImages.find_template(R.img(fruits[index]))
        if res:
            print("领取：",res["center_x"], res["center_y"], res["confidence"])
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
    res = Ocr.mlkitocr_v2(pattern=r"点击任意位置继续")
    if res:
        for r in res:
            HID点击(r.center_x, r.center_y)

def 快速开始():
    res = FindImages.find_template(R.img("../lele/快速开始.png"))
    if res:
        首页()
        print("快速开始:",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        time.sleep(4)
        弹窗处理(2)

def 自动():
    res2 = FindImages.find_template(R.img("../lele/自动.png"))
    if res2:
        print("自动",res2["center_x"], res2["center_y"], res2["confidence"])
        HID点击(res2["center_x"], res2["center_y"])
        文字点击("自动开火")
        #调整炮()
        KeyValue.save('zidong_button',True)

def 捕鱼():
   弹窗处理(2)
   文字点击("立即前往")
   time.sleep(5)
   #调整炮()
   time.sleep(5)
   道具("../lele/瞄准.png")
   time.sleep(5)
   道具("../lele/冰.png")
   time.sleep(5)
   道具("../lele/招鱼.png")
   time.sleep(5)
   道具("../lele/大炮.png")
   任务转换()
   完成任务()
   任务转换()
   time.sleep(5)
   升炮()
   time.sleep(5)
   升炮2()
   time.sleep(5)
   适配横屏点击(1208, 30)
   文字点击("立即前往")
   time.sleep(2)
   #调整炮()

def 道具(val):
    res = FindImages.find_template(R.img(val), rect=适配横屏区域(987, 937, 1480, 1079), confidence=0.5)
    if res:
        if val=="../lele/大炮.png" or val=="../lele/瞄准.png":
            HID点击(res["center_x"], res["center_y"],5000)
        else:
            HID点击(res["center_x"], res["center_y"])

def 完成任务():
    time.sleep(1)
    res = Ocr.mlkitocr_v2(rect=适配横屏区域(922, 0, 1523, 167), pattern=r"新手任务")
    if res:
        for r in res:
            print(r)
            HID点击(r.center_x,r.center_y)

def 任务转换():
    time.sleep(1)
    res = FindImages.find_template(R.img("../lele/img_1788588931453.png"), rect=适配横屏区域(853, 0, 1619, 258))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        完成任务()

def 升炮():
    res = Ocr.paddleocr(rect=适配横屏区域(47, 170, 490, 383), pattern=r"炮倍")
    if res:
        for r in res:
            print("升炮:",r)
            HID点击(r.center_x,r.center_y)

def 红点活动():
    time.sleep(1)
    fruits = ["../lele/红点11.png","../lele/红点1.png", "../lele/红点2.png", "../lele/红点3.png", "../lele/红点4.png", "../lele/红点5.png", "../lele/红点6.png", "../lele/红点7.png", "../lele/红点8.png", "../lele/红点10.png"]
    for index in range(len(fruits)):
        res = FindImages.find_template(R.img(fruits[index]), confidence=0.95, ori=1)
        if res:
            print("红点:",res["center_x"], res["center_y"], res["confidence"])
            HID点击(res["center_x"], res["center_y"])
            time.sleep(1)
            文字点击("领取")
            文字点击("仙气点亮")
            文字点击("下次一定")
            红点活动3()
            弹窗关闭()

def 红点活动3():
    time.sleep(1)
    fruits = ["../lele/红点11.png","../lele/红点1.png", "../lele/红点2.png", "../lele/红点3.png", "../lele/红点4.png", "../lele/红点5.png", "../lele/红点6.png", "../lele/红点7.png", "../lele/红点8.png", "../lele/红点10.png"]
    for index in range(len(fruits)):
        res2 = FindImages.find_template(R.img(fruits[index]), rect=适配横屏区域(400, 0, 2289, 1054), confidence=0.95, ori=1)
        if res2:
            print("红点活动3",res2["center_x"], res2["center_y"], res2["confidence"])
            HID点击(res2["center_x"], res2["center_y"])
            文字点击("领取")
            确定()
            文字点击("下次一定")
            文字点击("仙气点亮")
            time.sleep(1)
            红点活动4()

def 红点活动4():
    time.sleep(1)
    fruits = ["../lele/红点11.png","../lele/红点1.png", "../lele/红点2.png", "../lele/红点3.png", "../lele/红点4.png", "../lele/红点5.png", "../lele/红点6.png", "../lele/红点7.png", "../lele/红点8.png", "../lele/红点10.png"]
    for index in range(len(fruits)):
        res2 = FindImages.find_template(R.img(fruits[index]), rect=适配横屏区域(400, 0, 2289, 1054), confidence=0.95, ori=1)
        if res2:
            print("红点活动3",res2["center_x"], res2["center_y"], res2["confidence"])
            HID点击(res2["center_x"], res2["center_y"])
            time.sleep(1)
            文字点击("领取")
            确定()
            文字点击("下次一定")
            文字点击("仙气点亮")
            time.sleep(1)    

def 红点活动2():
    time.sleep(1)
    res2 = FindImages.find_all_template(R.img("../lele/红点11.png","../lele/红点1.png", "../lele/红点2.png", "../lele/红点3.png", "../lele/红点4.png", "../lele/红点5.png", "../lele/红点6.png", "../lele/红点7.png", "../lele/红点8.png", "../lele/红点10.png"), rect=适配横屏区域(400, 0, 2289, 1054), confidence=0.95, ori=1)
    if res2:
        for r in res2:
            print("红点2:",r["center_x"], r["center_y"], r["confidence"])
            HID点击(r["center_x"], r["center_y"])
            文字点击("领取")
            确定()
            文字点击("下次一定")
            time.sleep(1)

def 文字点击(val):
    time.sleep(1)
    res = Ocr.paddleocr(pattern=r""+val+"")
    if res:
        for r in res:
            time.sleep(1)
            HID点击(r.center_x, r.center_y)
            time.sleep(1)
            if val=="立即前往":
                time.sleep(1)
                返回()

def 文字点击范围(val,val2):
    time.sleep(1)
    res = Ocr.paddleocr(rect=适配横屏区域(val2[0], val2[1], val2[2], val2[3]), pattern=r""+val+"")
    if res:
        for r in res:
            time.sleep(1)
            HID点击(r.center_x, r.center_y)
            time.sleep(1)
            if val=="立即前往":
                time.sleep(1)
                返回()

def 活动处理():
    弹窗关闭()
    七日福利()
    弹窗关闭()
    圣辉祈愿()
    弹窗关闭()
    神兵好礼()
    弹窗关闭()
    新手启航()
    弹窗关闭()
    精彩活动()
    指引()
    弹窗关闭()

def 确定():
    res = FindImages.find_template(R.img("../lele/确定.png"), rect=适配横屏区域(691, 203, 1700, 803))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])

def 文字关闭():
   vals= ['个人信息','直升炮倍','获取祈愿币','砸蛋奖励','超级神兵','超级福利','继续比赛']
   for index in range(len(vals)):
    res = Ocr.paddleocr(pattern=r""+vals[index]+"")
    if res:
        弹窗关闭()

def 指引():
    res = FindImages.find_template(R.img("../lele/威力.png"))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])

def 精彩活动():
    res = FindImages.find_template(R.img("../lele/精彩活动.png"))
    if res:
        print("精彩活动",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        nums = 0
        while (nums <5):
            红点活动2()
            if nums==3:
                适配横屏滑动(551, 886, 537, 280, 3000)
            time.sleep(1)
            文字点击("领取")
            确定()
            文字点击("下次一定")
            文字点击("确认")
            nums = nums + 1
        弹窗关闭()

def 兑换码(val=''):
    if val:
        nums = 0
        while (nums <6):
            time.sleep(1)
            res = FindImages.find_template(R.img("../lele/精彩活动.png"))
            if res:
                print("精彩活动",res["center_x"], res["center_y"], res["confidence"])
                HID点击(res["center_x"], res["center_y"])
                time.sleep(1)
                适配横屏滑动(551, 886, 537, 280, 1000)
                time.sleep(1)
                适配横屏滑动(551, 886, 537, 280, 1000)
                文字点击范围("兑换码",[308,0,774,1080])
                输入兑换码(val)
                弹窗关闭()
                break

def 输入兑换码(val):
    time.sleep(1)
    res = Ocr.paddleocr(pattern=r"请输入礼包兑换码")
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
                兑换()
                time.sleep(1)
                duihuanma = Ocr.mlkitocr_v2(rect=适配横屏区域(488, 205, 2079, 861), pattern=r"您已领取奖励")
                if duihuanma:
                    文字点击("确定")
                    KeyValue.save('duihuanmaFlag',True)
                    return
                time.sleep(1)
                HID点击(r.center_x, r.center_y)
                取消()
                文字点击("确定")
        KeyValue.save('duihuanmaFlag',True)

def 兑换():
    time.sleep(1)
    res = FindImages.find_template(R.img("../lele/兑换.png"))
    if res:
        print("兑换",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])

def 取消():
    time.sleep(7)
    res = FindImages.find_template(R.img("../lele/取消.png"))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])

def 新手启航():
    res = FindImages.find_template(R.img("../lele/新手启航.png"))
    if res:
        print("新手启航",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        time.sleep(1)
        nums = 0
        while (nums <5):
            红点活动2()
            if nums==3:
                适配横屏滑动(1531, 641, 0, 641, 3000)
            time.sleep(1)
            文字点击("领取")
            确定()
            文字点击("下次一定")
            nums = nums + 1
        弹窗关闭()

def 神兵好礼():
    res = FindImages.find_template(R.img("../lele/神兵好礼.png"))
    if res:
        print("神兵好礼",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        time.sleep(1)
        res2 = FindImages.find_template(R.img("../lele/神兵祈愿.png"))
        if res2:
            print("神兵祈愿",res2["center_x"], res2["center_y"], res2["confidence"])
            HID点击(res2["center_x"], res2["center_y"])
            nums = 0
            while (nums <2):
                红点活动2()
                文字点击("领取")
                确定()
                文字点击("下次一定")
                nums = nums + 1
            弹窗关闭()

def 升炮2():
    res = FindImages.find_template(R.img("../lele/升炮2.png"))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        文字点击("升炮")
        文字点击("领取")
        弹窗关闭()

def 圣辉祈愿():
    res = FindImages.find_template(R.img("../lele/圣辉祈愿.png"))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        nums = 0
        while (nums <2):
            红点活动2()
            文字点击("领取")
            确定()
            文字点击("全部祈愿")
            文字点击("每日奖励")
            nums = nums + 1
        弹窗关闭()

def 七日福利():
    res = FindImages.find_template(R.img("../lele/七日福利.png"))
    if res:
        print("七日福利",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        nums = 0
        while (nums <5):
            文字点击("领取")
            nums = nums + 1
        弹窗关闭()

def 调整炮():
    res = FindImages.find_template(R.img("../lele/调整炮.png"))
    if res:
        print(res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        time.sleep(1)
        res2 = FindImages.find_template(R.img("../lele/1亿.png","../lele/8千万.png","../lele/5千万.png","../lele/4千万.png","../lele/3千万.png","../lele/2千万.png"), ori=7)
        if res2:
            HID点击(res2["center_x"], res2["center_y"])

def 返回():
    time.sleep(6)
    res = FindImages.find_template(R.img("../lele/返回.png"), rect=适配横屏区域(110, 6, 423, 761))
    if res:
        print("返回",res["center_x"], res["center_y"], res["confidence"])
        HID点击(res["center_x"], res["center_y"])
        文字点击("离开")
        文字点击("确认离开")
        time.sleep(3)
        首页()

def 首页():
    弹窗处理(5)
    time.sleep(1)
    红点活动()
    弹窗关闭()
    nums = 0
    while (nums <3):
        time.sleep(1)
        适配横屏滑动(249, 455, 1816, 455, 3000)
        nums = nums + 1
    time.sleep(1)
    适配横屏点击(1135, 554)
    time.sleep(3)