from ascript.android.node import Selector
from ascript.android.system import R
from .ocr_common import 普通查找文字, 精准查找文字
from ascript.android.system import Device
from ascript.android.screen import FindImages

# 导入HID硬件封装

from .hid_helper import HID点击, HID返回, HID输入文本, HID清空输入框, HID粘贴, 适配点击, 适配滑动
from .live_tag import 检测直播间弹窗并关闭
from .ks_common import 点击首页, 返回精选页不点击, 生成随机数, 获取图片坐标, 点击搜索框, 搜索关键字, 搜索页菜单
from .resolution_common import 适配横坐标, 适配偏移纵坐标, 适配顶部纵坐标, 适配区域, 适配横向偏移, 适配纵向偏移

import random
import time

OCR_CONFIDENCE_HIGH = 0.7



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
    节点列表 = Selector(6).id("^live_gift$").find_all() or []
    if any(节点.visible for 节点 in 节点列表):
        return True
    if 未命中返回:
        HID返回()
    return False


def 检测抢好物坐标():
    return FindImages.find_template(R.img("购物抢好物.png"), scale_range=[0.8, 1.2], confidence=0.8)


def 检测标签(name):
    try:
        res = 普通查找文字(name, rect=适配区域(7, 1534, 1004, 2235), confidence=0.9)
    except Exception as e:
        print(f"OCR检测标签异常 {name}, err:{e}")
        return False
    return bool(res)


def 返回视频页():
    wait_cnt = 0
    if wait_cnt > 5:
        time.sleep(生成随机数(1, 1))
        pinglun = 普通查找文字("首页", rect=适配区域(0, 2194, 1069, 2395),
                           confidence=OCR_CONFIDENCE_HIGH)
        if pinglun:
            print("---退出直播间---")
            return
        HID返回()
        wait_cnt += 1


def 随机滑动视频():
    count = 生成随机数(4, 6)
    for _ in range(count):
        time.sleep(生成随机数(3, 6))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
                生成随机数(1200, 1500))


def 直播间点赞():
    count = 生成随机数(130, 160)
    print(f"直播间点赞数量：{count / 2}")
    for _ in range(count):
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


def 直播间评论():
    评论 = 精准查找文字("说点什么", rect=适配区域(2,2193,457,2357), timeout=6, confidence=0.9)
    if 评论 is None:
        print("直播间评论：未确认评论输入框，跳过本次评论")
        return False

    if not HID点击(评论["center_x"], 评论["center_y"], dur=30):
        print("直播间评论：点击输入框失败")
        return False
    time.sleep(生成随机数(3, 3))
    if not HID粘贴():
        print("直播间评论：HID 粘贴失败，跳过发送")
        return False
    time.sleep(生成随机数(3, 3))
    评论 = 精准查找文字("说点什么", rect=适配区域(2, 2193, 457, 2357), timeout=3, confidence=0.9)
    if 评论 is not None:
        print("直播间评论：粘贴后重新打开评论框")
        if not HID点击(评论["center_x"], 评论["center_y"], dur=30):
            print("直播间评论：重新打开评论框失败")
            return False
        time.sleep(1)

    发送 = 精准查找文字("发送", rect=适配区域(787,1007,1077,2357), timeout=6, confidence=0.9)
    if 发送 is None:
        print("直播间评论：未确认发送按钮，跳过发送")
        return False

    if not HID点击(发送["center_x"], 发送["center_y"]):
        print("直播间评论：点击发送按钮失败")
        return False
    time.sleep(生成随机数(3, 5))
    return True


def drama_name_list(drama_raw):
    # 按 | 分割，去除每个名称前后空格，过滤空字符串
    drama_list = [item.strip() for item in drama_raw.split("|") if item.strip()]
    return drama_list


def 购物直播间操作():
    count = 生成随机数(2, 3)
    print(f"---进入直播间:循环操作：{count}次")
    for i in range(count):
        time.sleep(生成随机数(10, 20))
        检测直播间礼物盒()
        time.sleep(生成随机数(2, 3))
        检测直播间弹窗并关闭()
        直播间点赞()
        time.sleep(生成随机数(60, 100))
        检测直播间弹窗并关闭()
        检测直播间礼物盒()
        time.sleep(生成随机数(2, 3))
        检测直播间弹窗并关闭()
        pinglun = ["主播辛苦了", "一直用你家产品", "用了好久了就是好用", "真的很好用", "支持支持支持主播",
                   "优惠力度挺大啊"]
        one = random.choice(pinglun)
        time.sleep(生成随机数(3, 5))
        HID输入文本(one)
        直播间评论()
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
    节点列表 = Selector(6).id("^live_shop_icon_shape_view$").find_all() or []
    候选 = [节点 for 节点 in 节点列表 if 节点.visible and 节点.enabled]
    if len(候选) != 1:
        print(f"小黄车：可见且启用的节点有 {len(候选)} 个，跳过打开")
        return

    区域 = 候选[0].rect
    x, y = 区域.centerX(), 区域.centerY()
    print(f"小黄车：节点唯一命中，点击坐标=({x}, {y})")
    if not HID点击(x, y):
        print("小黄车：HID 点击失败")
        return

    time.sleep(生成随机数(10, 15))
    操作小黄车()
    检测直播间礼物盒()
    for _ in range(3):
        time.sleep(生成随机数(1, 2))
        检测直播间礼物盒()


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
            购物直播间操作()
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
    搜索页购物操作(global_start, global_timeout_sec)
    time.sleep(生成随机数(3, 5))
    if not 返回精选页不点击():
        return False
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
        zhibojian = 目标购物直播间(name)
        if zhibojian:
            time.sleep(生成随机数(5, 10))
            if not 返回精选页不点击():
                return False
        # 保留原有：无论是否命中，直接下滑
        time.sleep(生成随机数(1, 5))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 500 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8),
                生成随机数(800, 1000))
    print("推荐页购物视频完毕")


def 目标购物直播间(name):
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
                购物直播间操作()
                return True
            faquan = 普通查找文字("直播发券", rect=适配区域(843, 893, 1080, 1339), confidence=0.9)
            if faquan:
                time.sleep(生成随机数(1, 2))
                偏移y = 生成随机数(适配偏移纵坐标(100, h), 适配偏移纵坐标(110, h))
                print(f"点击发券:({faquan.center_x},{faquan.center_y + 偏移y}) 分辨率{w}x{h}")
                HID点击(faquan.center_x, faquan.center_y + 偏移y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True
            choujiang = 普通查找文字("直播抽奖", rect=适配区域(843, 893, 1080, 1339), confidence=0.9)
            if choujiang:
                time.sleep(生成随机数(1, 2))
                偏移y = 生成随机数(适配偏移纵坐标(100, h), 适配偏移纵坐标(110, h))
                print(f"点击抽奖:({choujiang.center_x},{choujiang.center_y + 偏移y}) 分辨率{w}x{h}")
                HID点击(choujiang.center_x, choujiang.center_y + 偏移y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True

            dachu = 普通查找文字("双11大促", rect=适配区域(843, 893, 1080, 1339), confidence=0.9)
            if dachu:
                time.sleep(生成随机数(1, 2))
                偏移y = 生成随机数(适配偏移纵坐标(100, h), 适配偏移纵坐标(110, h))
                print(f"点击大促:({dachu.center_x},{dachu.center_y + 偏移y}) 分辨率{w}x{h}")
                HID点击(dachu.center_x, dachu.center_y + 偏移y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True

            zhibomaihuo = 普通查找文字("直播卖货", rect=适配区域(2,1560,261,1930), confidence=0.9)
            if zhibomaihuo:
                time.sleep(生成随机数(1, 2))
                HID点击(zhibomaihuo.center_x, zhibomaihuo.center_y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True

            zhibojian = 普通查找文字("点击进入直播间", rect=适配区域(203, 1384, 927, 1697), confidence=0.9)
            if zhibojian:
                time.sleep(生成随机数(1, 2))
                HID点击(zhibojian.center_x, zhibojian.center_y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True
            maihuo = 普通查找文字("旗舰店卖货", rect=适配区域(0, 1500, 391, 1842), confidence=0.9)
            if maihuo:
                time.sleep(生成随机数(1, 2))
                HID点击(maihuo.center_x, maihuo.center_y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True
            maihuo1 = 普通查找文字("品牌店卖货", rect=适配区域(0, 1500, 391, 1842), confidence=0.9)
            if maihuo1:
                time.sleep(生成随机数(1, 2))
                HID点击(maihuo1.center_x, maihuo1.center_y)
                print(f"观看推荐页购物直播间:{tag}")
                购物直播间操作()
                return True
    return False


def 刷推荐页购物视频(drama_name, run_time_sec, ksVersion):
    print(f"刷推荐页购物标签启动，设定总运行时长:{run_time_sec}秒")
    # 开始时间
    global_start = time.time()
    time.sleep(生成随机数(10, 20))
    if not 点击首页(ksVersion):
        return False
    time.sleep(生成随机数(3, 5))
    if 推荐页观看购物视频(drama_name, global_start, run_time_sec) is False:
        return False
    time.sleep(生成随机数(3, 5))
    if not 返回精选页不点击():
        return False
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
    HID输入文本(one)
    直播间评论()
    time.sleep(生成随机数(20, 30))
    检测直播间礼物盒()
    打开小黄车()
    time.sleep(生成随机数(2, 3))
    检测直播间弹窗并关闭()
    time.sleep(生成随机数(20, 30))