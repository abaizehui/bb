# recommend_video.py 推荐页刷视频标签【独立完整脚本】
from ascript.android.system import R
from ascript.android.system import Device
from .ocr_common import 精准查找文字
from ascript.android.screen import FindImages
from .hid_helper import HID点击, HID输入文本, 适配点击, 适配滑动
from .ks_common import 点击首页, 随机滑动视频, 返回精选页不点击, 生成随机数, 获取图片坐标

from .live_tag import 直播间点赞, 直播间评论, 直播间小手柄, 检测直播间弹窗并关闭, 检测是否在直播间
import random
import time

OCR_CONFIDENCE_HIGH = 0.7
IMG_CONFIDENCE = 0.7


#直播间分组配置，集中管理，后续新增分组只改这里
LIVE_GROUP_CONFIG = {
    "捕鱼大咖-小说": [
        "推荐页捕鱼大咖直播间.png",
        "推荐页捕鱼大咖-老六直播间.png",
        "推荐页捕鱼大咖-二鬼直播间.png",
        "推荐页捕鱼大咖-强子直播间.png"
    ],
    "捕鱼大咖-短剧": [
        "推荐页捕鱼大咖直播间.png",
        "推荐页捕鱼大咖-老六直播间.png",
        "推荐页捕鱼大咖-二鬼直播间.png",
        "推荐页捕鱼大咖-强子直播间.png"
    ],
    "鱼乐达人-小说": [
        "推荐页鱼乐达人直播间.png",
        "推荐页捕鱼三人行直播间.png",
        "推荐页捕鱼王直播间.png",
        "推荐页鱼乐开心果直播间.png"
    ],
    "鱼乐达人-短剧": [
        "推荐页鱼乐达人直播间.png",
        "推荐页捕鱼三人行直播间.png",
        "推荐页捕鱼王直播间.png",
        "推荐页鱼乐开心果直播间.png"
    ],
    "乐乐捕鱼-小说": [
        "推荐页乐乐捕鱼官方直播间.png",
        "推荐页捕鱼老孽直播间.png"
    ],
    "乐乐捕鱼-短剧": [
        "推荐页乐乐捕鱼官方直播间.png",
        "推荐页捕鱼老孽直播间.png"
    ]
}

#直播间名字分组配置，集中管理，后续新增分组只改这里
LIVE_NAME_GROUP_CONFIG = {
    "捕鱼大咖-小说": [
        "直播间捕鱼大咖名字.png",
        "直播间捕鱼大咖-老六名字.png",
        "直播间捕鱼大咖-二鬼名字.png",
        "直播间捕鱼大咖-强子名字.png"
    ],
    "捕鱼大咖-短剧": [
        "直播间捕鱼大咖名字.png",
        "直播间捕鱼大咖-老六名字.png",
        "直播间捕鱼大咖-二鬼名字.png",
        "直播间捕鱼大咖-强子名字.png"
    ],
    "鱼乐达人-小说": [
        "直播间鱼乐达人名字.png",
        "直播间捕鱼三人行名字.png",
        "直播间捕鱼王名字.png",
        "直播间鱼乐开心果名字.png"
    ],
     "鱼乐达人-短剧": [
        "直播间鱼乐达人名字.png",
        "直播间捕鱼三人行名字.png",
        "直播间捕鱼王名字.png",
        "直播间鱼乐开心果名字.png"
    ],
    "乐乐捕鱼-小说": [
        "直播间乐乐捕鱼官方名字.png",
        "直播间捕鱼老孽名字.png"
    ],
    "乐乐捕鱼-短剧": [
        "直播间乐乐捕鱼官方名字.png",
        "直播间捕鱼老孽名字.png"
    ]
}

def 概率(name, rate=10):
    hit = random.randint(1, 100) <= rate
    print(f"{name},是否命中:{hit}")
    return hit

def 检测标签(name):
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    rect = [int(w * 0.0), int(h * 0.68), int(w * 0.98), int(h * 0.95)]
    try:
        res = 精准查找文字(name, rect=rect, confidence=OCR_CONFIDENCE_HIGH)
    except Exception as e:
        print(f"OCR检测标签异常 {name}, err:{e}")
        return False
    return bool(res)

def 视频点赞():
    res = 获取图片坐标("视频点赞.png")
    if res:
        time.sleep(1)
        HID点击(res["center_x"], res["center_y"])
        print("---推荐页视频点赞---")


def 视频收藏():
    res = 获取图片坐标("视频收藏.png")
    if res:
        time.sleep(1)
        HID点击(res["center_x"], res["center_y"])
        print("---推荐页视频收藏---")


def 视频完播(name):
    tag_set = {"鱼乐", "三人行", "乐乐", "大咖", "达人"}
    print(f"视频完播:{name}")
    for tag in tag_set:
        if 检测标签(tag):
            print(f"模糊匹配:{tag}")
            return True
    return False


def 检测目标直播间(name):
    # 先检测是否存在直播标识
    zhibojian = FindImages.find_template(R.img("推荐页直播中.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    img_list = LIVE_GROUP_CONFIG[name]
    if zhibojian:
        for img_name in img_list:
            mubiao = FindImages.find_template(R.img(img_name), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
            if mubiao:
                print(f"目标直播间：{img_name}")
                return True

    zhibojian1 = FindImages.find_template(R.img("推荐页直播中1.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    if zhibojian1:
        for img_name in img_list:
            mubiao = 获取图片坐标(img_name)
            if mubiao:
                print(f"目标直播间：{img_name}")
                return True
    return False


def 推荐页观看直播(name):

    img_list = LIVE_NAME_GROUP_CONFIG[name]
    target_found = False
    for img_name in img_list:
        mubiao = FindImages.find_template(R.img(img_name), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if mubiao:
            target_found = True
            break

    if not target_found:
        print(f"非目标直播间直接返回")
        if not 返回精选页不点击():
            return False
        time.sleep(生成随机数(2,3))
        return

    print(f"推荐页观看直播间开始")
    for i in range(生成随机数(2,3)):
        #检测是否误进直播间
        if not 检测是否在直播间():
            if not 返回精选页不点击():
                return False
            return
        time.sleep(生成随机数(60,100))
        检测直播间弹窗并关闭()
        直播间点赞()
        time.sleep(生成随机数(60,100))
        检测直播间弹窗并关闭()
            # 上层业务
        pinglun = ["主播辛苦了", "不错不错不错", "技术主播好厉害", "厉害了我的哥", "支持支持支持主播", "主播太猛了"]
        one = random.choice(pinglun)
        time.sleep(生成随机数(3,5))
        HID输入文本(one)
        直播间评论()
        time.sleep(生成随机数(60,100))
        检测直播间弹窗并关闭()
        直播间小手柄()
        time.sleep(生成随机数(180,300))
        检测直播间弹窗并关闭()
        print(f"---直播间循环操作：{i+1}次---")
    print("直播间完成活跃")
    if not 返回精选页不点击():
        return False
    print("推荐页观看直播间结束")
    

def 推荐页观看视频(name, global_start_ts, global_timeout_sec):
    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"已到达设定总时长 {global_timeout_sec}s，退出推荐页刷视频")
            break
        zhibojian = 检测目标直播间(name)
        if zhibojian:
            print("---观看推荐页直播间---")
            time.sleep(生成随机数(5,10))
            适配点击(生成随机数(200, 800), 生成随机数(800, 1400))
            time.sleep(生成随机数(3,5))
            if 推荐页观看直播(name) is False:
                return False
        else:
            #检测是否误进直播间
            if 检测是否在直播间():
                if not 返回精选页不点击():
                    return False
            else:
                print("---观看推荐页视频---")
                if not 视频完播(name):
                    print("非目标视频，滑动下一个")
                else:
                    time.sleep(生成随机数(20,30))
                    if 概率("视频点赞"):
                        视频点赞()
                    time.sleep(生成随机数(5,10))
                    if 概率("视频收藏"):
                        视频收藏()
                    time.sleep(生成随机数(20,30))
        # 保留原有：无论是否命中，直接下滑
        time.sleep(生成随机数(1,5))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(800, 1000))
    print("推荐页观看视频完毕")


def 刷推荐页视频(name, run_time_sec: int, ksVersion):
    #开始时间
    global_start = time.time()
    time.sleep(生成随机数(10, 20))
    if not 点击首页(ksVersion):
        return False
    time.sleep(生成随机数(3, 5))
    if 推荐页观看视频(name, global_start, run_time_sec) is False:
        return False
    time.sleep(生成随机数(3, 5))
    if not 返回精选页不点击():
        return False
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--推荐页视频完成--")
