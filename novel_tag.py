# novel_tag.py 小说标签

from ascript.android.system import R
from ascript.android.screen import Ocr
from ascript.android.screen import FindImages

# 导入HID硬件封装

from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID清空输入框, HID粘贴
from .live_tag import 直播间点赞, 直播间评论, 直播间小手柄, 检测直播间弹窗并关闭
from .ks_common import 随机滑动视频, 点击首页, 返回精选页, 返回精选页不点击, 生成随机数, 适配区域, 适配点击, 适配滑动, 适配横向偏移, 获取图片坐标, 获取彩色图片坐标, 点击搜索框, 搜索关键字, 搜索页菜单坐标,搜索页菜单, 检测推荐页弹窗


import random
import time

MAX_BACK_RETURN_PAGE = 5
MAX_RETRY_BACK_LIVE_PAGE = 5
OCR_CONFIDENCE_HIGH = 0.8
OCR_CONFIDENCE_MID = 0.8
IMG_CONFIDENCE = 0.7
POP_IMG_CONFIDENCE = 0.8

def 检测标签(name):
    try:
        Ocr.set_engine("paddle")
        res = Ocr.find(name, rect=适配区域(63, 330, 1036, 2041), mode=None, binary=-1, confidence=OCR_CONFIDENCE_HIGH, image=None)
    except Exception as e:
        print(f"OCR检测标签异常 {name}, err:{e}")
        return False
    return bool(res)


def 获取广告坐标():
    guanggao = FindImages.find_template(R.img("搜索页广告标识.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    print(f"搜索页小说广告坐标：{guanggao}")
    if guanggao:
        return guanggao
    guanggao1 = FindImages.find_template(R.img("搜索页广告标识1.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    print(f"搜索页小说广告1坐标：{guanggao1}")
    if guanggao1:
        return guanggao1
    shipinguanggao = FindImages.find_template(R.img("搜索页视频类广告标识.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    print(f"搜索页短剧广告坐标：{shipinguanggao}")
    if shipinguanggao:
        return shipinguanggao
    return None

def 退出当前小说():
    
    back_cnt = 0
    while back_cnt < MAX_BACK_RETURN_PAGE:
        检测小说免广并关闭()
        time.sleep(生成随机数(1,2))
        likai = 获取图片坐标("小说-坚持离开.png")
        if likai:
            HID点击(likai["center_x"], likai["center_y"])
            time.sleep(生成随机数(2,3))
            zonghe = 搜索页菜单坐标("综合")
            if zonghe:
                return True
        likai1 = 获取图片坐标("小说-坚持离开1.png")
        if likai1:
            HID点击(likai1["center_x"], likai1["center_y"])
            time.sleep(生成随机数(2,3))
            zonghe = 搜索页菜单坐标("综合")
            if zonghe:
                return True
        tuichui = 获取图片坐标("小说-直接退出.png")
        if tuichui:
            HID点击(tuichui["center_x"], tuichui["center_y"])
            time.sleep(生成随机数(2,3))
            zonghe = 搜索页菜单坐标("综合")
            if zonghe:
                return True
        zonghe = 搜索页菜单坐标("综合")
        if zonghe:
            return True
        HID返回()
        back_cnt +=1
        time.sleep(生成随机数(1,2))
    print(f"退出当前小说：回退{MAX_BACK_RETURN_PAGE}次仍然失败，页面异常")
    return False

def 返回小说页():
    back_cnt = 0
    while back_cnt < MAX_BACK_RETURN_PAGE:
        mianguang = 获取图片坐标("小说页看视频免广告.png")
        if mianguang:
            print("---返回小说页---")
            return True
        mianguang1 = 获取图片坐标("小说页看视频免广告1.png")
        if mianguang1:
            print("---返回小说页---")
            return True
        HID返回()
        back_cnt +=1
        time.sleep(生成随机数(2,4))
    print(f"返回小说页：回退{MAX_BACK_RETURN_PAGE}次仍然失败，页面异常")
    return False

def 检测是否在直播间():
    shuodianshenme = FindImages.find_template(R.img("直播间说点什么.png"),rect=适配区域(0, 2118, 1067, 2361), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    if shuodianshenme:
        return True
    sangedian = FindImages.find_template(R.img("直播间三个点按钮.png"), rect=适配区域(0, 2118, 1067, 2361), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    if sangedian:
        return True
    liwu = FindImages.find_template(R.img("直播间礼物盒.png"), rect=适配区域(0, 2118, 1067, 2361), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
    if liwu:
        return True
    return False


def 检测小说免广并关闭():
    mianguang = 获取图片坐标("小说页看视频免广告.png")
    if mianguang:
        return True
    mianguang1 = 获取图片坐标("小说页看视频免广告1.png")
    if mianguang1:
        return True
    guanbi = 获取图片坐标("小说-后可领取奖励关闭按钮.png")
    if guanbi:
        HID点击(guanbi["center_x"], guanbi["center_y"])
        time.sleep(生成随机数(2, 3))
        gb = 获取图片坐标("小说-免广关闭按钮.png")
        if gb:
            HID点击(gb["center_x"], gb["center_y"])
            return True
    guanbi1 = 获取图片坐标("小说-后可领取奖励关闭按钮1.png")
    if guanbi1:
        HID点击(guanbi1["center_x"], guanbi1["center_y"])
        time.sleep(生成随机数(2, 3))
        gb = 获取图片坐标("小说-免广关闭按钮.png")
        if gb:
            HID点击(gb["center_x"], gb["center_y"])
            return True
    guanbi2 = 获取图片坐标("小说-后可领取奖励关闭按钮2.png")
    if guanbi2:
        HID点击(guanbi2["center_x"], guanbi2["center_y"])
        time.sleep(生成随机数(2, 3))
        gb = 获取图片坐标("小说-免广关闭按钮.png")
        if gb:
            HID点击(gb["center_x"], gb["center_y"])
            return True
    guanbi3 = 检测是否在直播间()
    if guanbi3:
        print("检测到直播间返回小说页")
        返回小说页()
    return False

def 进入直播间(count):
    try:
        time.sleep(生成随机数(5,10))
        print(f"---进入直播间循环操作：{count}次")
        for i in range(count):
            time.sleep(生成随机数(10,20))
            检测直播间弹窗并关闭()
            直播间点赞()
            time.sleep(生成随机数(10,20))
            检测直播间弹窗并关闭()
             # 上层业务
            pinglun = ["主播辛苦了", "不错不错不错", "技术主播好厉害", "厉害了我的哥", "支持支持支持主播", "我来下载了"]
            one = random.choice(pinglun)
            time.sleep(生成随机数(3,5))
            直播间评论(HID输入文本(one))
            time.sleep(生成随机数(10,20))
            检测直播间弹窗并关闭()
            直播间小手柄()
            time.sleep(生成随机数(30,60))
            检测直播间弹窗并关闭()
            print(f"---直播间循环操作：{i+1}次---")
        print(f"直播间完成活跃")
        return True
    except Exception as e:
        print(f"进入直播间内部异常 {str(e)}")
        return False

    
def 捕鱼直播间坐标():
    zhibojian = None
    for name in ("小说-进入直播.png", "小说-进入直播1.png"):
        pos = FindImages.find_template(R.img(name), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if pos:
            zhibojian = pos
            break
    if not zhibojian:
        return None
    for tag in ("鱼乐", "三人行", "乐乐", "大咖", "达人"):
        if 检测标签(tag):
            return zhibojian
    return None

def 滑动小说():
    适配滑动(1000 + 生成随机数(-8, 8), 2100 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 2100 + 生成随机数(-8, 8), 生成随机数(430, 630))


def 连续关闭免广(次数):
    for _ in range(次数):
        time.sleep(生成随机数(1, 2))
        检测小说免广并关闭()


def 阅读小说(global_start_ts, global_timeout_sec):
    count = 生成随机数(10, 15)
    for i in range(count):
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"【搜索页小说阅读结束】")
            return
        检测小说免广并关闭()
        time.sleep(生成随机数(2, 3))
        zhibojian = 捕鱼直播间坐标()
        if zhibojian:
            连续关闭免广(8)
            HID点击(zhibojian["center_x"], zhibojian["center_y"])
            进入直播间(生成随机数(1, 2))
            返回小说页()
            time.sleep(生成随机数(1, 2))
        else:
            连续关闭免广(6)
        滑动小说()
    print("本次阅读小说结束")


def 搜索页阅读操作(global_start_ts, global_timeout_sec):
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 400 + 生成随机数(-8, 8), 生成随机数(1500, 1600))
    time.sleep(生成随机数(2, 5))
    适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 400 + 生成随机数(-8, 8), 生成随机数(1500, 1600))
    while True:
        if time.time() - global_start_ts >= global_timeout_sec:
            print(f"【搜索页小说阅读结束】")
            break
        guanggao = 获取广告坐标()
        if guanggao:
            time.sleep(生成随机数(5, 10))
            HID点击(guanggao["center_x"] - 适配横向偏移(生成随机数(50, 100)), guanggao["center_y"])
            count = 生成随机数(5,8)
            for i in range(count):
                time.sleep(生成随机数(2, 3))
                mianfeiyuedu = None
                yuedu = FindImages.find_template(R.img("搜索页小说免费阅读.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
                if yuedu:
                    HID点击(yuedu["center_x"], yuedu["center_y"])
                    阅读小说(global_start_ts, global_timeout_sec)
                    time.sleep(生成随机数(3, 5))
                    退出当前小说()
                    break
                time.sleep(生成随机数(2, 3))
                yuedu1 = FindImages.find_template(R.img("搜索页小说免费阅读1.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
                if yuedu1:
                    HID点击(yuedu1["center_x"], yuedu1["center_y"])
                    阅读小说(global_start_ts, global_timeout_sec)
                    time.sleep(生成随机数(3, 5))
                    退出当前小说()
                    break

                time.sleep(生成随机数(2, 3))
                yuedu2 = FindImages.find_template(R.img("搜索页小说免费阅读2.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
                if yuedu2:
                    HID点击(yuedu2["center_x"], yuedu2["center_y"])
                    阅读小说(global_start_ts, global_timeout_sec)
                    time.sleep(生成随机数(3, 5))
                    退出当前小说()
                    break

        time.sleep(生成随机数(2, 3))
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 400 + 生成随机数(-8, 8), 生成随机数(1500, 1600))
    print("--免费阅读小说标签完成--")


def drama_name_list(drama_raw):
    # 按 | 分割，去除每个名称前后空格，过滤空字符串
    drama_list = [item.strip() for item in drama_raw.split("|") if item.strip()]
    return drama_list

def 搜索页小说(drama_name, global_timeout_sec, ksVersion):
    print(f"搜索页小说标签启动，设定总运行时长:{global_timeout_sec}秒")
    global_start = time.time()
    time.sleep(生成随机数(5, 10))
    点击首页(ksVersion)
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(3, 5))
    HID清空输入框()
    name = random.choice(drama_name_list(drama_name))
    HID输入文本(name)
    time.sleep(生成随机数(2, 3))
    点击搜索框()
    time.sleep(生成随机数(2, 3))
    搜索关键字(name)
    time.sleep(生成随机数(3, 5))
    搜索页菜单("综合")
    time.sleep(生成随机数(3, 5))
    搜索页阅读操作(global_start, global_timeout_sec)
    time.sleep(生成随机数(3, 5))
    返回精选页不点击()
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--搜索页小说标签完成--")
