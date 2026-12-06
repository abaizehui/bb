from ascript.android.system import R
from ascript.android.screen import Ocr
from ascript.android.system import Device
from ascript.android.screen import FindImages

# 导入HID硬件封装

from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID清空输入框, HID粘贴
from .live_tag import 直播间小手柄, 检测直播间弹窗并关闭, 检测是否在直播间
from .ks_common import 点击首页, 返回精选页, 返回精选页不点击, 生成随机数, 适配横坐标, 适配偏移纵坐标, 适配顶部纵坐标, 适配区域, 适配点击, 适配滑动, 适配横向偏移, 适配纵向偏移, 获取图片坐标, 点击搜索框, 搜索关键字, \
    搜索页菜单坐标, 搜索页菜单, 检测推荐页弹窗

import random
import re
import time
import json

OCR_CONFIDENCE_HIGH = 0.7

disp = Device.display()
W = disp.widthPixels
H = disp.heightPixels


def randomUniform(min, max):
    return round(random.uniform(min, max), 2)


def 检测分享弹窗():
    fenxiang = 获取图片坐标("分享给朋友.png")
    if fenxiang:
        print(f"关闭弹窗")
        适配点击(生成随机数(250, 800), 生成随机数(400, 800))
        time.sleep(生成随机数(1, 2))
        return

    shanghua = 获取图片坐标("自动上滑.png")
    if shanghua:
        print(f"关闭弹窗")
        适配点击(生成随机数(250, 800), 生成随机数(400, 800))
        time.sleep(生成随机数(1, 2))
        return

    shezhi = 获取图片坐标("更多播放设置.png")
    if shezhi:
        print(f"关闭弹窗")
        适配点击(生成随机数(250, 800), 生成随机数(400, 800))
        time.sleep(生成随机数(1, 2))
        return


def 检测直播间礼物盒(未命中返回=True):
    liwu = FindImages.find_template(R.img("直播间礼物盒.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    if liwu:
        return True
    liwu1 = FindImages.find_template(R.img("直播间礼物盒1.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    if liwu1:
        return True
    Ocr.set_engine("paddle")
    guankan = Ocr.find("观看", rect=适配区域(766,44,1080,223), mode=None, binary=-1, confidence=OCR_CONFIDENCE_HIGH, image=None)
    if guankan:
        return True
    if 未命中返回:
        HID返回()
    return False


def 检测抢好物坐标():
    return FindImages.find_template(R.img("购物抢好物.png"), scale_range=[0.8, 1.2], confidence=0.8)


def 检测立即购买坐标():
    return FindImages.find_template(R.img("购物立即购买.png"), scale_range=[0.8, 1.2], confidence=0.8)


def 检测了解详情坐标():
    return FindImages.find_template(R.img("购物了解详情.png"), scale_range=[0.8, 1.2], confidence=0.8)


def 检测标签(name):
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    try:
        Ocr.set_engine("paddle")
        res = Ocr.find(name, rect=适配区域(7,1534,1004,2235), mode=None, binary=-1, confidence=OCR_CONFIDENCE_HIGH, image=None)
    except Exception as e:
        print(f"OCR检测标签异常 {name}, err:{e}")
        return False
    return bool(res)


def 返回视频页():
    wait_cnt = 0
    Ocr.set_engine("paddle")
    if wait_cnt > 5:
        time.sleep(生成随机数(1, 1))
        pinglun = Ocr.find("发条有爱评论", rect=适配区域(0, 2194, 1069, 2395), mode=None, binary=-1,
                           confidence=OCR_CONFIDENCE_HIGH, image=None)
        if pinglun:
            print("---退出直播间---")
            return
        HID返回()
        wait_cnt += 1


def 随机滑动视频():
    count = 生成随机数(4, 6)
    for i in range(count):
        time.sleep(生成随机数(3, 6))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
                生成随机数(1200, 1500))


def 直播间点赞():
    count = 生成随机数(130, 160)
    print(f"直播间点赞数量：{count / 2}")
    for i in range(count):
        time.sleep(randomUniform(0.03, 0.06))
        适配点击(生成随机数(300, 700), 生成随机数(700, 1000), 打印=False)
    print("直播间点赞数量完成")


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


def 直播间评论(target_text):
    res = None
    sangedian = FindImages.find_template(R.img("直播间三个点按钮.png"), rect=适配区域(0, 2220, 150, 2350), confidence=0.7)
    if sangedian:
        res = sangedian

    sangedian1 = FindImages.find_template(R.img("直播间三个点按钮1.png"), rect=适配区域(0, 2220, 150, 2350), confidence=0.7)
    if sangedian1:
        res = sangedian1

    if not res:
        return False

    HID点击(res["center_x"] + 适配横向偏移(250), res["center_y"])
    time.sleep(生成随机数(1, 2))
    HID粘贴()
    time.sleep(生成随机数(4, 6))
    fasong = FindImages.find_template(R.img("直播间发送按钮.png"), rect=适配区域(558,980,1080,1892), confidence=0.7)
    if fasong:
        HID点击(fasong["center_x"], fasong["center_y"])
        time.sleep(生成随机数(3, 5))
        return True
    fasong1 = FindImages.find_template(R.img("直播间发送按钮1.png"), rect=适配区域(558,980,1080,1892), confidence=0.7)
    if fasong1:
        HID点击(fasong1["center_x"], fasong1["center_y"])
        time.sleep(生成随机数(3, 5))
        return True
    fasong2 = FindImages.find_template(R.img("直播间发送按钮2.png"), rect=适配区域(558,980,1080,1892), confidence=0.7)
    if fasong2:
        HID点击(fasong2["center_x"], fasong2["center_y"])
        time.sleep(生成随机数(3, 5))
        return True
    print("直播间评论：未识别发送按钮，评论发送失败")
    return False


def drama_name_list(drama_raw):
    # 按 | 分割，去除每个名称前后空格，过滤空字符串
    drama_list = [item.strip() for item in drama_raw.split("|") if item.strip()]
    return drama_list


def 购物直播间操作(global_start_ts, global_timeout_sec):
    count = 生成随机数(2, 3)
    print(f"---进入直播间:循环操作：{count}次")
    for i in range(count):
        time.sleep(生成随机数(10, 20))
        检测直播间礼物盒()
        time.sleep(生成随机数(2, 3))
        检测直播间弹窗并关闭()
        直播间点赞()
        time.sleep(生成随机数(60, 100))
        检测直播间礼物盒()
        time.sleep(生成随机数(2, 3))
        检测直播间弹窗并关闭()
        pinglun = ["主播辛苦了", "一直用你家产品", "用了好久了就是好用", "真的很好用", "支持支持支持主播",
                   "优惠力度挺大啊"]
        one = random.choice(pinglun)
        time.sleep(生成随机数(3, 5))
        直播间评论(HID输入文本(one))
        time.sleep(生成随机数(60, 100))
        检测直播间礼物盒()
        打开小黄车()
        time.sleep(生成随机数(2, 3))
        检测直播间弹窗并关闭()
        time.sleep(生成随机数(60, 100))
        检测直播间礼物盒()
        time.sleep(生成随机数(2, 3))
        检测直播间弹窗并关闭()
        time.sleep(生成随机数(60, 100))
        检测直播间礼物盒()
        检测直播间弹窗并关闭()
        print(f"---直播间循环操作：{i + 1}次---")


def 打开小黄车():
    xiaohuangche = FindImages.find_template(R.img("购物小黄车.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    print(f"小黄车：{xiaohuangche}")
    if xiaohuangche:
        HID点击(xiaohuangche["center_x"], xiaohuangche["center_y"])
        time.sleep(生成随机数(10, 15))
        操作小黄车()
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        return

    xiaohuangche1 = FindImages.find_template(R.img("购物小黄车1.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    print(f"小黄车1：{xiaohuangche1}")
    if xiaohuangche1:
        HID点击(xiaohuangche1["center_x"], xiaohuangche1["center_y"])
        time.sleep(生成随机数(10, 15))
        操作小黄车()
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        return

    xiaohuangche2 = FindImages.find_template(R.img("购物小黄车2.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    print(f"小黄车2：{xiaohuangche2}")
    if xiaohuangche2:
        HID点击(xiaohuangche2["center_x"], xiaohuangche2["center_y"])
        time.sleep(生成随机数(10, 15))
        操作小黄车()
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()
        return


def 操作小黄车():
    shangpin1 = FindImages.find_template(R.img("购物车商品1.png"), rect=适配区域(10, 900, 150, 2200), confidence=0.7)
    if shangpin1:
        time.sleep(生成随机数(5, 8))
        HID点击(shangpin1["center_x"] + 适配横向偏移(生成随机数(30, 200)), shangpin1["center_y"] + 适配纵向偏移(生成随机数(30, 200)))
        print("---浏览1号商品---")
        随机滑动视频()
        随机滑动视频()
        随机滑动视频()
        time.sleep(生成随机数(5, 8))
        return

    shangpin2 = FindImages.find_template(R.img("购物车商品2.png"), rect=适配区域(10, 900, 150, 2200), confidence=0.7)
    if shangpin2:
        time.sleep(生成随机数(5, 8))
        HID点击(shangpin2["center_x"] + 适配横向偏移(生成随机数(30, 200)), shangpin2["center_y"] + 适配纵向偏移(生成随机数(30, 200)))
        print("---浏览2号商品---")
        随机滑动视频()
        随机滑动视频()
        随机滑动视频()
        time.sleep(生成随机数(5, 8))
        return

    shangpin3 = FindImages.find_template(R.img("购物车商品3.png"), rect=适配区域(10, 900, 150, 2200), confidence=0.7)
    if shangpin3:
        time.sleep(生成随机数(5, 8))
        HID点击(shangpin3["center_x"] + 适配横向偏移(生成随机数(30, 200)), shangpin3["center_y"] + 适配纵向偏移(生成随机数(30, 200)))
        print("---浏览3号商品---")
        随机滑动视频()
        随机滑动视频()
        随机滑动视频()
        time.sleep(生成随机数(5, 8))
        return


def 搜索页购物操作(global_start_ts, global_timeout_sec):
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
            生成随机数(1200, 1500))
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
            生成随机数(1200, 1500))
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
            生成随机数(1200, 1500))
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
            生成随机数(1200, 1500))
    wait_cnt = 0
    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"【搜索购物结束】")
            break
        time.sleep(生成随机数(2, 5))
        guanggao = 获取广告坐标()
        if guanggao:
            time.sleep(生成随机数(5, 10))
            HID点击(guanggao["center_x"] - 适配横向偏移(生成随机数(50, 100)), guanggao["center_y"])
            time.sleep(生成随机数(10, 25))
            break
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 400 + 生成随机数(-8, 8),
                生成随机数(1500, 1600))
        wait_cnt += 1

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
            print(f"【搜索购物结束】")
            break
        time.sleep(生成随机数(20, 40))
        qianghaowu = 检测抢好物坐标()
        if qianghaowu:
            time.sleep(生成随机数(1, 2))
            HID点击(qianghaowu["center_x"], qianghaowu["center_y"])
            购物直播间操作(global_start_ts, global_timeout_sec)
            time.sleep(生成随机数(3, 5))
            返回视频页()

        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
                生成随机数(800, 1000))
        time.sleep(生成随机数(1, 2))
        检测分享弹窗()
    print("--搜索购物标签完成--")


def 搜索页购物(drama_name, global_timeout_sec, ksVersion):
    print(f"搜索页购物标签启动，设定总运行时长:{global_timeout_sec}秒")
    global_start = time.time()
    time.sleep(生成随机数(5, 10))
    点击首页(ksVersion)
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(2, 3))
    HID清空输入框()
    name = random.choice(drama_name_list(drama_name))
    HID输入文本(name)
    点击搜索框()
    time.sleep(生成随机数(2, 3))
    搜索关键字(name)
    time.sleep(生成随机数(3, 5))
    搜索页菜单("视频")
    time.sleep(生成随机数(3, 5))
    搜索页购物操作(global_start, global_timeout_sec)
    time.sleep(生成随机数(3, 5))
    返回精选页不点击()
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--搜索页购物标签完成--")
    return True


def 推荐页观看购物视频(name, global_start_ts, global_timeout_sec):
    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"已到达设定总时长 {global_timeout_sec}s，退出推荐页刷视频")
            break
        检测推荐页弹窗()
        zhibojian = 目标购物直播间(name, global_start_ts, global_timeout_sec)
        if zhibojian:
            time.sleep(生成随机数(5, 10))
            返回精选页不点击()
        # 保留原有：无论是否命中，直接下滑
        time.sleep(生成随机数(1, 5))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
                生成随机数(800, 1000))
    print("推荐页购物视频完毕")


def 目标购物直播间(name, global_start_ts, global_timeout_sec):
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    tag_set = drama_name_list(name)
    for tag in tag_set:
        if 检测标签(tag):
            print(f"识别到直播间标签:{tag}")
            qianghaowu = 检测抢好物坐标()
            if qianghaowu:
                time.sleep(生成随机数(1, 2))
                HID点击(qianghaowu["center_x"], qianghaowu["center_y"])
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True
            faquan = FindImages.find_template(R.img("购物直播发券.png"), rect=适配区域(843, 893, 1080, 1339), confidence=0.7)
            if faquan:
                time.sleep(生成随机数(1, 2))
                偏移y = 生成随机数(适配偏移纵坐标(100, h), 适配偏移纵坐标(110, h))
                print(f"点击发券:({faquan['center_x']},{faquan['center_y'] + 偏移y}) 分辨率{w}x{h}")
                HID点击(faquan["center_x"], faquan["center_y"] + 偏移y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True
            choujiang = FindImages.find_template(R.img("购物直播抽奖.png"), rect=适配区域(843, 893, 1080, 1339), confidence=0.7)
            if choujiang:
                time.sleep(生成随机数(1, 2))
                偏移y = 生成随机数(适配偏移纵坐标(100, h), 适配偏移纵坐标(110, h))
                print(f"点击抽奖:({choujiang['center_x']},{choujiang['center_y'] + 偏移y}) 分辨率{w}x{h}")
                HID点击(choujiang["center_x"], choujiang["center_y"] + 偏移y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True

            dachu = FindImages.find_template(R.img("购物双11大促.png"), rect=适配区域(843, 893, 1080, 1339), confidence=0.7)
            if dachu:
                time.sleep(生成随机数(1, 2))
                偏移y = 生成随机数(适配偏移纵坐标(100, h), 适配偏移纵坐标(110, h))
                print(f"点击大促:({dachu['center_x']},{dachu['center_y'] + 偏移y}) 分辨率{w}x{h}")
                HID点击(dachu["center_x"], dachu["center_y"] + 偏移y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True

            zhibojian = FindImages.find_template(R.img("购物点击进入直播间.png"), rect=适配区域(203, 1384, 927, 1697),confidence=0.7)
            if zhibojian:
                time.sleep(生成随机数(1, 2))
                HID点击(zhibojian["center_x"], zhibojian["center_y"])
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True
            zhibojian1 = FindImages.find_template(R.img("购物点击进入直播间1.png"), rect=适配区域(203, 1384, 927, 1697),confidence=0.7)
            if zhibojian1:
                time.sleep(生成随机数(1, 2))
                HID点击(zhibojian1["center_x"], zhibojian1["center_y"])
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True
            maihuo = FindImages.find_template(R.img("购物旗舰店卖货.png"),rect=适配区域(0,1500,391,1842),confidence=0.7)
            if maihuo:
                time.sleep(生成随机数(1, 2))
                HID点击(maihuo["center_x"], maihuo["center_y"])
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True
            maihuo1 = FindImages.find_template(R.img("购物品牌店卖货.png"),rect=适配区域(0,1500,391,1842),confidence=0.7)
            if maihuo1:
                time.sleep(生成随机数(1, 2))
                HID点击(maihuo1["center_x"], maihuo1["center_y"])
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作(global_start_ts, global_timeout_sec)
                return True
    return False


def 刷推荐页购物视频(drama_name, run_time_sec, ksVersion):
    print(f"刷推荐页购物标签启动，设定总运行时长:{run_time_sec}秒")
    # 开始时间
    global_start = time.time()
    time.sleep(生成随机数(10, 20))
    点击首页(ksVersion)
    time.sleep(生成随机数(3, 5))
    推荐页观看购物视频(drama_name, global_start, run_time_sec)
    time.sleep(生成随机数(3, 5))
    返回精选页不点击()
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))


def 开包购物操作():
    time.sleep(生成随机数(10, 20))
    检测直播间礼物盒()
    time.sleep(生成随机数(2, 3))
    检测直播间弹窗并关闭()
    直播间点赞()
    time.sleep(生成随机数(20, 30))
    检测直播间礼物盒()
    time.sleep(生成随机数(2, 3))
    检测直播间弹窗并关闭()
    pinglun = ["主播辛苦了", "一直用你家产品", "用了好久了就是好用", "真的很好用", "支持支持支持主播", "优惠力度挺大啊"]
    one = random.choice(pinglun)
    time.sleep(生成随机数(3, 5))
    直播间评论(HID输入文本(one))
    time.sleep(生成随机数(20, 30))
    检测直播间礼物盒()
    打开小黄车()
    time.sleep(生成随机数(2, 3))
    检测直播间弹窗并关闭()
    time.sleep(生成随机数(20, 30))