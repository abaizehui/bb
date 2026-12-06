from ascript.android.system import R
from ascript.android.screen import Ocr
from ascript.android.screen import FindImages
from ascript.android.system import Device
from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID清空输入框, HID粘贴
from .ks_common import 随机滑动视频, 点击首页, 返回精选页, 返回精选页不点击, 生成随机数, 适配横坐标, 适配偏移纵坐标, 适配顶部纵坐标, 适配区域, 适配点击, 适配滑动, 获取图片坐标, 点击搜索框, 搜索关键字, 搜索页菜单坐标,搜索页菜单


import random
import re
import time
import json

MAX_BACK_RETURN_PAGE = 12
MAX_RETRY_CLICK_SEARCH = 8
MAX_SLIDE_MENU = 5
IMG_CONFIDENCE = 0.95
CONTENT_IMG_CONFIDENCE = 0.8
OCR_CONFIDENCE = 0.7
# 连广个数不固定，这个上限只用来防止画面卡住后一直循环
MAX_单轮连广 = 15
# 本轮进入购物的次数，每 2 个转化 1 个。每轮开始时清零
本轮购物次数 = 0

# 开关打开且命中对应图标，才算这一类。购物可以配多张，命中任意一张即可。
内容标识图 = {
    "小说": ["开包小说.png"],
    "短剧": [
        {"img": "开包免费观看.png", "rect": [130, 1700, 1000, 2350]},
    ],
    "购物": [
        {"img": "开包购物.png", "rect": [11, 1522, 1080, 2400]},
        {"img": "开包购物1.png", "rect": [11, 1522, 1080, 2400]},
        {"img": "购物小黄车.png", "rect": [596, 2196, 1080, 2383]},
        {"img": "购物小黄车1.png", "rect": [596, 2196, 1080, 2383]},
        {"img": "购物小黄车2.png", "rect": [596, 2196, 1080, 2383]},
    ],
}


def 检测弹窗():
    print("检测任务中心弹窗")
    for a in range(3):
        time.sleep(1)
        tankuang = FindImages.find_template(R.img("任务中心弹框关闭按钮.png"), rect=适配区域(200, 211, 1080, 786), confidence=IMG_CONFIDENCE)
        if tankuang:
            print(f"关闭弹窗:({tankuang['center_x']},{tankuang['center_y']})")
            HID点击(tankuang["center_x"], tankuang["center_y"])
            return True
        tankuang1 = FindImages.find_template(R.img("任务中心弹框关闭按钮1.png"), rect=适配区域(200, 211, 1080, 786), confidence=IMG_CONFIDENCE)
        if tankuang1:
            print(f"关闭弹窗:({tankuang1['center_x']},{tankuang1['center_y']})")
            HID点击(tankuang1["center_x"], tankuang1["center_y"])
            return True
    print("未发现关闭按钮")
    return False

def 检测购物直播间():
    xiaohuangche = FindImages.find_template(R.img("购物小黄车.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    print(f"小黄车：{xiaohuangche}")
    if xiaohuangche:
        return True

    xiaohuangche1 = FindImages.find_template(R.img("购物小黄车1.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    print(f"小黄车1：{xiaohuangche1}")
    if xiaohuangche1:
        return True

    xiaohuangche2 = FindImages.find_template(R.img("购物小黄车2.png"), rect=适配区域(596, 2196, 1080, 2383), confidence=0.7)
    print(f"小黄车2：{xiaohuangche2}")
    if xiaohuangche2:
        return True
    return False

def 进入任务中心(ksVersion):
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    if ksVersion == "正版":
        sx = 生成随机数(适配横坐标(70, w), 适配横坐标(100, w))
        sy = 生成随机数(适配顶部纵坐标(120, h), 适配顶部纵坐标(150, h))
        print(f"---任务中心--- 分辨率{w}x{h} 坐标({sx},{sy})")
        HID点击(sx, sy)
        time.sleep(生成随机数(2, 3))
        renwu = FindImages.find_template(R.img("任务中心.png"), rect=适配区域(30, 150, 1000, 600), confidence=IMG_CONFIDENCE)
        if renwu:
            print(f"进入任务中心:({renwu['center_x']},{renwu['center_y']})")
            HID点击(renwu["center_x"],renwu["center_y"])
            return True
        print("未找到任务中心入口")
        return False
        
    if ksVersion == "极速版":
        print(f"极速版识别开包去赚钱 区域:[554, 2169, 1080, 2400] 分辨率{w}x{h}")
        try:
            去赚钱 = FindImages.find_template(R.img("开包去赚钱.png"), rect=适配区域(554, 2169, 1080, 2400), confidence=IMG_CONFIDENCE)
        except Exception as e:
            print(f"开包去赚钱未就绪, err:{e}")
            去赚钱 = None
        if 去赚钱:
            print(f"点击开包去赚钱:({去赚钱['center_x']},{去赚钱['center_y']})")
            HID点击(去赚钱["center_x"], 去赚钱["center_y"])
            return True
        print("未找到开包去赚钱")
        return False
    
    print(f"未进入任务中心:{ksVersion}")
    return False



def 查找开包标识(类别):
    图片配置 = 内容标识图[类别]
    图片列表 = [图片配置] if isinstance(图片配置, str) else 图片配置
    for 项 in 图片列表:
        if isinstance(项, str):
            图片名 = 项
            rect = None
        else:
            图片名 = 项["img"]
            rect = 适配区域(项["rect"][0], 项["rect"][1], 项["rect"][2], 项["rect"][3])
        print(f"查找{类别}标识:{图片名} 区域:{rect}")
        try:
            if rect:
                res = FindImages.find_template(R.img(图片名), rect=rect, confidence=CONTENT_IMG_CONFIDENCE)
            else:
                res = FindImages.find_template(R.img(图片名), confidence=CONTENT_IMG_CONFIDENCE)
        except Exception as e:
            print(f"{类别}标识图未就绪:{图片名}, err:{e}")
            continue
        if res:
            print(f"开包标识命中:{图片名} 坐标:({res['center_x']},{res['center_y']})")
            return res
        print(f"未命中{类别}标识:{图片名}")
    return None


def 判断当前内容类别(开启任务):
    if isinstance(开启任务, str):
        开启任务 = [开启任务]
    检查顺序 = [name for name in ("小说", "短剧", "购物") if name in 开启任务]
    print(f"开包勾选:{检查顺序}，判断当前内容类别")
    for 类别 in 检查顺序:
        坐标 = 查找开包标识(类别)
        if 坐标:
            print(f"当前内容属于:{类别}")
            return 类别, 坐标
    print("当前内容不属于已勾选类别")
    return None, None


def 检测分享弹窗():
    print("检测分享弹窗")
    for name in ("分享给朋友.png", "自动上滑.png", "更多播放设置.png"):
        pos = 获取图片坐标(name)
        if pos:
            x = 生成随机数(250, 800)
            y = 生成随机数(400, 800)
            print(f"关闭分享弹窗:{name} 点击:({x},{y})")
            适配点击(x, y)
            time.sleep(生成随机数(1, 2))
            return
    print("未发现分享弹窗")


def 开包短剧逻辑(坐标):
    等待秒 = 生成随机数(30, 50)
    print(f"进入短剧，先等待{等待秒}秒")
    time.sleep(等待秒)
    print(f"点击免费观看:({坐标['center_x']},{坐标['center_y']})")
    HID点击(坐标["center_x"], 坐标["center_y"])
    等待秒 = 生成随机数(10, 15)
    print(f"点击免费观看后等待{等待秒}秒")
    time.sleep(等待秒)
    print("识别开包短剧选集 区域:[1, 2200, 195, 2390]")
    try:
        选集 = FindImages.find_template(R.img("开包短剧选集.png"), rect=适配区域(1, 2200, 195, 2390), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包短剧选集未就绪, err:{e}")
        选集 = None
    if not 选集:
        print("未命中开包短剧选集")
        return 返回金币页()
    print(f"命中开包短剧选集，点击:({选集['center_x']},{选集['center_y']})")
    HID点击(选集["center_x"], 选集["center_y"])
    等待秒 = 生成随机数(3, 5)
    print(f"点击选集后等待{等待秒}秒")
    time.sleep(等待秒)
    次数 = 生成随机数(2, 3)
    print(f"开始上滑{次数}次，从下往上 区域:[438, 1582, 486, 2050]")
    for i in range(次数):
        x1 = 生成随机数(438, 486)
        y1 = 2050
        x2 = 生成随机数(438, 486)
        y2 = 1582
        print(f"上滑{i + 1}/{次数}:({x1},{y1})->({x2},{y2})")
        适配滑动(x1, y1, x2, y2, 生成随机数(800, 1200))
        if i < 次数 - 1:
            time.sleep(生成随机数(1, 2))
    点击x = 生成随机数(249, 811)
    点击y = 生成随机数(1441, 2017)
    print(f"滑动完成，随机点击:({点击x},{点击y}) 区域:[249, 1441, 811, 2017]")
    适配点击(点击x, 点击y)
    等待秒 = 生成随机数(5, 8)
    print(f"随机点击后等待{等待秒}秒")
    time.sleep(等待秒)
    print("重新识别开包短剧选集 区域:[1, 2200, 195, 2390]")
    try:
        再次选集 = FindImages.find_template(R.img("开包短剧选集.png"), rect=适配区域(1, 2200, 195, 2390), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包短剧选集未就绪, err:{e}")
        再次选集 = None
    if 再次选集:
        print(f"重新点击选集:({再次选集['center_x']},{再次选集['center_y']})")
        HID点击(再次选集["center_x"], 再次选集["center_y"])
    else:
        print(f"未再次命中选集，点击上次坐标:({选集['center_x']},{选集['center_y']})")
        HID点击(选集["center_x"], 选集["center_y"])
    等待秒 = 生成随机数(120, 180)
    print(f"短剧转化等待{等待秒}秒")
    time.sleep(等待秒)
    print("短剧转化结束")
    return 返回金币页()


def 开包小说逻辑(坐标):
    print(f"进入小说，标识:{内容标识图['小说']}，具体步骤后续补充")
    return False


def 是否转化购物():
    global 本轮购物次数
    本轮购物次数 += 1
    转化 = 本轮购物次数 % 2 == 0
    print(f"本轮第{本轮购物次数}个购物，{'转化' if 转化 else '不转化'}")
    return 转化


def 开包购物逻辑(坐标):
    from .gouwu_tag import 开包购物操作
    from .live_tag import 检测直播间弹窗并关闭
    print("进入购物，检测是否为购物直播间")
    是直播间 = 检测购物直播间()
    if 是直播间:
        print("当前是购物直播间")
    else:
        print("当前是卡片购物")
    print("判断是否转化")
    if not 是否转化购物():
        if 是直播间:
            print("购物直播间不转化，先检测弹窗")
            检测直播间弹窗并关闭()
        等待秒 = 生成随机数(120, 150)
        print(f"本个购物不转化，等待{等待秒}秒")
        time.sleep(等待秒)
        if 是直播间:
            print("购物直播间不转化等待结束，再检测弹窗")
            检测直播间弹窗并关闭()
        return True
    if 是直播间:
        print("购物直播间转化，执行直播间操作")
        开包购物操作()
        print("购物直播间操作结束，返回金币页")
        return 返回金币页()
    等待秒 = 生成随机数(35, 50)
    print(f"卡片购物转化，等待{等待秒}秒后重新识别开包购物")
    time.sleep(等待秒)
    购物坐标 = 查找开包标识("购物")
    if not 购物坐标:
        print("未重新识别到开包购物，无法进入直播间")
        return True
    print(f"点击进入直播间:({购物坐标['center_x']},{购物坐标['center_y']})")
    HID点击(购物坐标["center_x"], 购物坐标["center_y"])
    开包购物操作()
    print("购物直播间操作结束，返回金币页")
    return 返回金币页()


def 是否在金币页():
    print("识别金币页:已成功领取 区域:[2, 81, 591, 238]")
    try:
        Ocr.set_engine("paddle")
        文字 = Ocr.find("已成功领取", rect=适配区域(2, 81, 591, 238), mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)
    except Exception as e:
        print(f"OCR识别已成功领取异常:{e}")
        return False
    if 文字:
        print(f"识别到已成功领取，当前在金币页:{文字}")
        return True
    print("未识别到已成功领取，不在金币页")
    return False


def 返回金币页():
    print("返回金币页")
    for i in range(MAX_BACK_RETURN_PAGE):
        if 是否在金币页():
            print("已回到金币页")
            return True
        print(f"返回上一页 {i + 1}/{MAX_BACK_RETURN_PAGE}")
        HID返回()
        等待秒 = 生成随机数(5, 8)
        print(f"返回后等待{等待秒}秒")
        time.sleep(等待秒)
    if 是否在金币页():
        print("已回到金币页")
        return True
    print("未回到金币页")
    return False


def 读取识别坐标(res):
    if isinstance(res, list):
        res = res[0] if res else None
    if not isinstance(res, dict):
        return None
    if "center_x" not in res or "center_y" not in res:
        return None
    return res


def 循环识别文字(文字名, rect, 次数=5):
    rect = 适配区域(rect[0], rect[1], rect[2], rect[3])
    for i in range(次数):
        print(f"识别{文字名} 第{i + 1}/{次数}次 区域:{rect}")
        try:
            Ocr.set_engine("paddle")
            res = Ocr.find(文字名, rect=rect, mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)
        except Exception as e:
            print(f"OCR识别{文字名}异常:{e}")
            res = None
        坐标 = 读取识别坐标(res)
        if 坐标:
            print(f"识别到{文字名}:({坐标['center_x']},{坐标['center_y']})")
            return 坐标
        print(f"未识别到{文字名}")
        if i < 次数 - 1:
            time.sleep(生成随机数(1, 2))
    return None


def 点击后处理换广告弹框():
    等待秒 = 生成随机数(3, 5)
    print(f"点击后等待弹框{等待秒}秒")
    time.sleep(等待秒)
    print("识别开包换一个广告 区域:[113, 667, 965, 1594]")
    try:
        换广告 = FindImages.find_template(R.img("开包换一个广告.png"), rect=适配区域(113, 667, 965, 1594), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包换一个广告未就绪, err:{e}")
        换广告 = None
    if 换广告:
        print(f"点击开包换一个广告:({换广告['center_x']},{换广告['center_y']})")
        HID点击(换广告["center_x"], 换广告["center_y"])
        print("已更换广告，返回后重新匹配类别")
        return True
    print("未识别到开包换一个广告，识别开包关闭按钮 区域:[113, 667, 965, 1594]")
    try:
        关闭 = FindImages.find_template(R.img("开包关闭按钮.png"), rect=适配区域(113, 667, 965, 1594), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包关闭按钮未就绪, err:{e}")
        关闭 = None
    if 关闭:
        print(f"识别到开包关闭按钮，点击:({关闭['center_x']},{关闭['center_y']})")
        HID点击(关闭["center_x"], 关闭["center_y"])
        print("已点击开包关闭按钮，本轮结束")
        return False
    print("未识别到开包关闭按钮，本轮继续")
    return True


def 换一个广告():
    等待秒 = 生成随机数(2, 3)
    print(f"换一个广告，先等待{等待秒}秒")
    time.sleep(等待秒)
    文字 = 循环识别文字("后可领取", [2, 81, 591, 238])
    if 文字:
        等待秒 = 生成随机数(3, 5)
        print(f"识别到后可领取:{文字}，等待{等待秒}秒后点击")
        time.sleep(等待秒)
        print(f"点击后可领取:({文字['center_x']},{文字['center_y']})")
        HID点击(文字["center_x"], 文字["center_y"])
        return 点击后处理换广告弹框()
    print("未识别到后可领取，识别开包直播间关闭按钮 区域:[893, 1, 1076, 201]")
    识别结果 = None
    try:
        识别结果 = FindImages.find_template(R.img("开包直播间关闭按钮.png"), rect=适配区域(893, 1, 1076, 201), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包直播间关闭按钮未就绪, err:{e}")
    print(f"开包直播间关闭按钮识别结果:{识别结果}")
    直播关闭 = 读取识别坐标(识别结果)
    if 直播关闭:
        print(f"识别到开包直播间关闭按钮，点击:({直播关闭['center_x']},{直播关闭['center_y']})")
        HID点击(直播关闭["center_x"], 直播关闭["center_y"])
        return 点击后处理换广告弹框()
    print("未识别到后可领取，本轮继续")
    return True


def 查找开包领取奖励():
    print("识别开包领取奖励")
    try:
        奖励 = FindImages.find_template(R.img("开包领取奖励.png"), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包领取奖励未就绪, err:{e}")
        奖励 = None
    if 奖励:
        print(f"识别到开包领取奖励:({奖励['center_x']},{奖励['center_y']})")
    else:
        print("未识别到开包领取奖励")
    return 奖励


def 下一个广告():
    print("下一个广告，循环识别已成功领取")
    文字 = 循环识别文字("已成功领取", [2, 81, 591, 238])
    if 文字:
        等待秒 = 生成随机数(5, 8)
        print(f"识别到已成功领取，等待{等待秒}秒后点击:({文字['center_x']},{文字['center_y']})")
        time.sleep(等待秒)
        HID点击(文字["center_x"], 文字["center_y"])
        等待秒 = 生成随机数(5, 8)
        print(f"点击已成功领取后等待{等待秒}秒")
        time.sleep(等待秒)
        奖励 = 查找开包领取奖励()
    else:
        print("未识别到已成功领取，检测直播间，按返回直到识别开包领取奖励")
        from .live_tag import 检测是否在直播间
        奖励 = None
        for i in range(MAX_BACK_RETURN_PAGE):
            奖励 = 查找开包领取奖励()
            if 奖励:
                print("已识别到开包领取奖励，继续")
                break
            if 检测是否在直播间():
                print(f"当前是直播间，返回 {i + 1}/{MAX_BACK_RETURN_PAGE}")
                HID返回()
            else:
                print(f"不是直播间，继续检测 {i + 1}/{MAX_BACK_RETURN_PAGE}")
            等待秒 = 生成随机数(2, 3)
            print(f"返回后等待{等待秒}秒")
            time.sleep(等待秒)
    if not 奖励:
        print("未识别到开包领取奖励，下一个广告未完成")
        return False
    print(f"点击开包领取奖励:({奖励['center_x']},{奖励['center_y']})")
    HID点击(奖励["center_x"], 奖励["center_y"])
    print("下一个广告完成")
    return True


def 执行选中类别(类别, 坐标):
    if not 类别:
        print("未识别到选中类别，检测礼物盒")
        from .gouwu_tag import 检测直播间礼物盒
        from .live_tag import 检测直播间弹窗并关闭
        if 检测直播间礼物盒(未命中返回=False):
            print("当前是直播间，检测弹窗")
            检测直播间弹窗并关闭()
            return False
        print("未检测到礼物盒，不是直播间")
        return None
    print(f"符合选中类别:{类别}，执行开包")
    if 类别 == "短剧":
        return 开包短剧逻辑(坐标)
    if 类别 == "小说":
        return 开包小说逻辑(坐标)
    if 类别 == "购物":
        return 开包购物逻辑(坐标)
    print(f"未知开包类别:{类别}")
    return False


def 本轮已结束():
    print("判断本轮是否结束")
    try:
        Ocr.set_engine("paddle")
        文字 = Ocr.find("任务中心", rect=适配区域(0, 20, 1080, 220), mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)
    except Exception as e:
        print(f"OCR识别任务中心异常:{e}")
        文字 = None
    if 文字:
        print(f"识别到任务中心，本轮结束:{文字}")
        return True
    print("未识别到任务中心")
    try:
        瓜分 = FindImages.find_template(R.img("开包瓜分百亿.png"), rect=适配区域(20, 50, 1060, 600), confidence=CONTENT_IMG_CONFIDENCE)
    except Exception as e:
        print(f"开包瓜分百亿未就绪, err:{e}")
        瓜分 = None
    if 瓜分:
        print(f"识别到开包瓜分百亿，本轮结束 坐标:({瓜分['center_x']},{瓜分['center_y']})")
        return True
    print("未识别到开包瓜分百亿，本轮继续")
    return False


def 连续开完一轮(开启任务):
    global 本轮购物次数
    本轮购物次数 = 0
    print("本轮购物计数清零")
    已处理个数 = 0
    本轮完成 = True
    while 已处理个数 < MAX_单轮连广:
        print("判断当前内容是否符合选中类别")
        类别, 坐标 = 判断当前内容类别(开启任务)
        if 类别:
            if 执行选中类别(类别, 坐标) is False:
                print("本轮未点完，不再开始下一轮")
                本轮完成 = False
                break
            print("开包完成，点击下一个广告")
            if 下一个广告() is False:
                print("下一个广告未完成，继续判断下一条")
        else:
            print("不符合选中类别")
            if 执行选中类别(None, None) is False:
                print("本轮结束")
                break
            print("换一个广告")
            if 换一个广告() is False:
                print("本轮结束")
                break
        已处理个数 += 1
        print(f"本轮已处理:{已处理个数}/{MAX_单轮连广}")
        time.sleep(生成随机数(2, 3))
        if 本轮已结束():
            break
    if 已处理个数 >= MAX_单轮连广:
        print(f"达到单轮保护上限{MAX_单轮连广}，结束本轮")
    print(f"本轮连续开完:{已处理个数}个")
    return 本轮完成


def 点击看广告得金币():
    wait_cnt = 0
    while True:
        print(f"查找看广告得金币 第{wait_cnt + 1}次")
        time.sleep(生成随机数(2, 3))
        检测弹窗()
        time.sleep(生成随机数(2, 3))
        ad = FindImages.find_template(R.img("看广告得金币.png"), confidence=IMG_CONFIDENCE)
        if ad:
            disp = Device.display()
            w = disp.widthPixels
            h = disp.heightPixels
            点进 = False
            for 点击次数 in range(3):
                if 点击次数 > 0:
                    print(f"第{点击次数 + 1}/3次重新识别看广告得金币")
                    try:
                        ad = FindImages.find_template(R.img("看广告得金币.png"), confidence=IMG_CONFIDENCE)
                    except Exception as e:
                        print(f"重新识别看广告得金币异常:{e}")
                        ad = None
                    if not ad:
                        print("重新识别未找到看广告得金币")
                        break
                x = ad["center_x"] + 生成随机数(适配横坐标(100, w), 适配横坐标(300, w))
                y = ad["center_y"] + 生成随机数(适配偏移纵坐标(50, h), 适配偏移纵坐标(100, h))
                print(f"第{点击次数 + 1}/3次点击看广告得金币:({ad['center_x']},{ad['center_y']}) 分辨率{w}x{h} 点击:({x},{y})")
                HID点击(x, y)
                time.sleep(生成随机数(3, 5))
                print("OCR识别任务中心 区域:[0, 20, 1080, 220]")
                try:
                    Ocr.set_engine("paddle")
                    任务中心 = Ocr.find("任务中心", rect=适配区域(0, 20, 1080, 220), mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)
                except Exception as e:
                    print(f"OCR识别任务中心异常:{e}")
                    任务中心 = None
                if 任务中心:
                    print(f"第{点击次数 + 1}/3次仍识别到任务中心:{任务中心}，点击未成功")
                else:
                    print("未识别到任务中心，点击成功")
                    点进 = True
                    break
            if 点进:
                return True
            print("3次都没点进看广告得金币")
            return False
        else:
            x1 = 400 + 生成随机数(-8, 8)
            y1 = 2000 + 生成随机数(-8, 8)
            x2 = 600 + 生成随机数(-8, 8)
            y2 = 400 + 生成随机数(-8, 8)
            print(f"未找到看广告得金币，上滑:({x1},{y1})->({x2},{y2})")
            适配滑动(x1, y1, x2, y2, 生成随机数(1500, 1600))
        if wait_cnt > 10:
            print("查找看广告得金币超过10次")
            return False
        wait_cnt += 1


def 搜索看广告得金币(开启任务, 轮次):
    try:
        轮次 = int(轮次)
    except Exception:
        轮次 = 1
    if 轮次 < 1:
        轮次 = 1
    for 当前轮 in range(轮次):
        print(f"=====开始第{当前轮 + 1}/{轮次}轮=====")
        if not 点击看广告得金币():
            print("未找到看广告得金币，尝试返回后再找")
            for i in range(3):
                print(f"返回上一页 {i + 1}/3")
                HID返回()
                time.sleep(生成随机数(1, 2))
            if not 点击看广告得金币():
                print("仍未找到看广告得金币，剩余轮次停止")
                return
        等待秒 = 生成随机数(2, 3)
        print(f"已进入广告，等待{等待秒}秒后再判断类别")
        time.sleep(等待秒)
        if 连续开完一轮(开启任务) is False:
            print("本轮未点完，剩余轮次停止")
            return
        等待秒 = 生成随机数(30, 60)
        print(f"本轮完成后等待{等待秒}秒")
        time.sleep(等待秒)
        print(f"=====第{当前轮 + 1}/{轮次}轮完成=====")


def 开包启动(global_name, global_timeout, ksVersion):
    if not global_name:
        print("开启任务为空，不执行开包")
        return False
    print(f"开包启动，设定运行:{global_name},运行时长:{global_timeout}轮,版本:{ksVersion}")
    global_start = time.time()
    print("开包启动等待")
    time.sleep(生成随机数(5, 10))
    print("点击首页")
    点击首页(ksVersion)
    time.sleep(生成随机数(3, 5))
    print("首页随机滑动")
    随机滑动视频()
    time.sleep(生成随机数(2, 3))

    print("准备进入任务中心")
    if 进入任务中心(ksVersion):
        time.sleep(生成随机数(3, 5))
        搜索看广告得金币(global_name, global_timeout)
    else:
        print("进入任务中心失败，跳过开包")
    
    time.sleep(生成随机数(3, 5))
    #返回精选页不点击()
    time.sleep(生成随机数(3, 5))
    print("开包结束前随机滑动")
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--开包完成--")
    return True
