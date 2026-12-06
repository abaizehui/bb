from ascript.android.system import R
from ascript.android.screen import Ocr
from ascript.android.system import Device
from ascript.android.screen import FindImages
# 导入HID硬件封装
from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID粘贴, HID清空输入框
from .coord import 适配横坐标, 适配偏移纵坐标, 适配底部纵坐标, 适配顶部纵坐标, 取分辨率, 适配纵坐标, 适配点, 适配区域, 适配横向偏移, 适配纵向偏移, 适配横屏横坐标, 适配横屏纵坐标, 适配横屏点, 适配横屏区域
import random
import time

MAX_BACK_RETURN_PAGE = 5
MAX_RETRY_CLICK_SEARCH = 15
MAX_RETRY_BACK_LIVE_PAGE = 10
MAX_SLIDE_MENU = 5
OCR_CONFIDENCE = 0.7
IMG_CONFIDENCE = 0.8
POP_IMG_CONFIDENCE = 0.8


def 生成随机数(min_val, max_val):
    return round(random.randint(min_val, max_val), 2)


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
    print(f"滑动适配 分辨率{w}x{h} 参考({x1},{y1})->({x2},{y2}) 实际({a},{b})->({c},{d})")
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

def 获取图片坐标(name, scale_range=None):
    res = FindImages.find_template(R.img(name), scale_range=scale_range, confidence=IMG_CONFIDENCE)
    print(f"获取图片坐标--名字：{name}--坐标：{res}")
    return res

def 获取彩色图片坐标(name):
    res = FindImages.find_template(R.img(name), confidence=IMG_CONFIDENCE, rgb=True)
    print(f"获取彩色图片坐标--名字：{name}--坐标：{res}")
    return res

def 点击搜索框():
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels

    中心x = 适配横坐标(985, w)
    中心y = 适配顶部纵坐标(129, h)
    x = 生成随机数(中心x - 4, 中心x + 4)
    y = 生成随机数(中心y - 4, 中心y + 4)
    print(f"---点击搜索框--- 分辨率{w}x{h} 坐标({x},{y})")
    time.sleep(生成随机数(1, 2))
    HID点击(x, y)
    time.sleep(生成随机数(3, 5))
    return True


def 检测推荐页弹窗():
    for a in range(3):
        time.sleep(生成随机数(2, 2))
        tankuang = 获取图片坐标("推荐页弹窗关闭按钮.png")
        if tankuang:
            print(f"关闭弹窗")
            HID点击(tankuang["center_x"], tankuang["center_y"])
            return True
        tankuang1 = 获取图片坐标("推荐页弹窗关闭按钮1.png")
        if tankuang1:
            print(f"关闭弹窗")
            HID点击(tankuang1["center_x"], tankuang1["center_y"])
            return True
        tankuang2 = 获取图片坐标("推荐页弹窗关闭按钮2.png")
        if tankuang2:
            print(f"关闭弹窗")
            HID点击(tankuang2["center_x"], tankuang2["center_y"])
            return True
    return False


def 已进入搜索结果():
    菜单 = 搜索页菜单坐标("综合")
    print(f"检测搜索结果页「综合」:{菜单}")
    return bool(菜单)

def 搜索关键字(name):
    print(f"---搜索关键字:{name}")
    for attempt in range(3):
        if attempt > 0:
            print(f"---搜索未成功，只返回上一页后重新搜索，第{attempt + 1}次---")
            HID返回()
            time.sleep(生成随机数(2, 3))
            HID清空输入框()
            HID输入文本(name)
            time.sleep(生成随机数(2, 3))
            点击搜索框()
        time.sleep(生成随机数(1, 2))
        HID粘贴()
        time.sleep(生成随机数(1, 2))
        disp = Device.display()
        w = disp.widthPixels
        h = disp.heightPixels
        # 搜索按钮 940,112,1033,172 的中心附近
        sx = 生成随机数(适配横坐标(968, w), 适配横坐标(1008, w))
        sy = 生成随机数(适配顶部纵坐标(134, h), 适配顶部纵坐标(152, h))
        print(f"---点击搜索按钮--- 分辨率{w}x{h} 坐标({sx},{sy})")
        HID点击(sx, sy)
        time.sleep(生成随机数(8, 10))
        if 已进入搜索结果():
            print(f"---搜索关键字完成:{name}")
            return True
    print(f"搜索关键字：重试3次仍未进入结果页 {name}")
    return False


def 搜索页菜单坐标(name):
    Ocr.set_engine("paddle")
    return Ocr.find(name, rect=适配区域(1, 162, 1020, 378), mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)

def 搜索页菜单(name):
    result = 搜索页菜单坐标(name)
    if result:
        HID点击(result["center_x"], result["center_y"])
        print(f"---点击搜索页菜单---{name}")
        time.sleep(生成随机数(2, 3))
        return True
    for i in range(MAX_SLIDE_MENU):
        适配滑动(600, 300, 450, 300)
        time.sleep(生成随机数(1, 2))
        menu = 搜索页菜单坐标(name)
        if menu:
            time.sleep(生成随机数(2, 3))
            HID点击(menu["center_x"], menu["center_y"])
            print(f"---点击搜索页菜单---{name}")
            return True
        print(f"没找到菜单,继续滑动，第{i+1}次")
    print(f"搜索页菜单：滑动{MAX_SLIDE_MENU}次仍然未找到菜单【{name}】")
    return False

def 随机滑动视频():
    count = 生成随机数(3,5)
    for i in range(count):
        time.sleep(生成随机数(5, 10))
        适配滑动(500 + 生成随机数(-8, 8), 1500 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(800, 1000))


def 点击首页(版本):
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    Ocr.set_engine("paddle")
    # 参考屏 1080x2400。正版点精选，极速版点首页
    shouye_rect = [
            适配横坐标(0, w),
            适配底部纵坐标(2183, h),
            适配横坐标(540, w),
            适配底部纵坐标(2383, h),
        ]
    检测推荐页弹窗()
    if 版本 == "极速版":
        shouye = Ocr.find("首页", rect=shouye_rect, mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)
        time.sleep(生成随机数(1, 2))
        if shouye:
            print("点击首页")
            HID点击(shouye["center_x"], shouye["center_y"])
            time.sleep(生成随机数(1, 2))
        
    else:
        jingxuan = Ocr.find("精选", rect=shouye_rect, mode=None, binary=-1, confidence=OCR_CONFIDENCE, image=None)
        time.sleep(生成随机数(1, 2))
        if jingxuan:
            print("点击精选页")
            HID点击(jingxuan["center_x"], jingxuan["center_y"])
            time.sleep(生成随机数(1, 2))
    return True


def 返回精选页():
    back_cnt = 0
    while back_cnt < MAX_BACK_RETURN_PAGE:
        jingxuanye = FindImages.find_template(R.img("正版精选页.png"),rect=适配区域(0, 2157, 1067, 2400), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if jingxuanye:
            print(f"返回到精选页坐标:{jingxuanye}")
            HID点击(jingxuanye["center_x"], jingxuanye["center_y"])
            return True

        shouye = FindImages.find_template(R.img("极速版首页.png"),rect=适配区域(0, 2157, 1067, 2400), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if shouye:
            time.sleep(生成随机数(1, 2))
            HID点击(shouye["center_x"], shouye["center_y"])
            return True
        shouye1 = FindImages.find_template(R.img("极速版首页1.png"),rect=适配区域(0, 2157, 1067, 2400), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if shouye1:
            time.sleep(生成随机数(1, 2))
            HID点击(shouye1["center_x"], shouye1["center_y"])
            time.sleep(生成随机数(1, 2))
            return True
        print(f"返回精选页：第{back_cnt + 1}/{MAX_BACK_RETURN_PAGE}次未识别到底部精选，按返回")
        HID返回()
        back_cnt += 1
        time.sleep(生成随机数(2, 3))
    print(f"返回精选页：回退{MAX_BACK_RETURN_PAGE}次仍然失败，页面异常")
    return False


def 返回精选页不点击():
    back_cnt = 0
    while back_cnt < MAX_BACK_RETURN_PAGE:
        jingxuanye = FindImages.find_template(R.img("正版精选页.png"),rect=适配区域(0, 2157, 1067, 2400), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if jingxuanye:
            print(f"返回到精选页坐标:{jingxuanye}")
            return True

        shouye = FindImages.find_template(R.img("极速版首页.png"),rect=适配区域(0, 2157, 1067, 2400), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if shouye:
            time.sleep(生成随机数(1, 2))
            return True
        shouye1 = FindImages.find_template(R.img("极速版首页1.png"),rect=适配区域(0, 2157, 1067, 2400), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if shouye1:
            return True
        print(f"返回精选页：第{back_cnt + 1}/{MAX_BACK_RETURN_PAGE}次未识别到底部精选，按返回")
        HID返回()
        back_cnt += 1
        time.sleep(生成随机数(2, 3))
    print(f"返回精选页：回退{MAX_BACK_RETURN_PAGE}次仍然失败，页面异常")
    return False


