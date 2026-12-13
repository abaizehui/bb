from ascript.android.node import Selector
from ascript.android.system import R
from .ocr_common import 精准查找文字
from ascript.android.system import Device
from ascript.android.screen import FindImages
# 导入HID硬件封装
from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID粘贴, HID清空输入框, 适配滑动
from .resolution_common import 适配横坐标, 适配底部纵坐标, 适配顶部纵坐标, 适配区域
import random
import time

MAX_BACK_RETURN_PAGE = 5
MAX_SLIDE_MENU = 5
IMG_CONFIDENCE = 0.8


def 生成随机数(min_val, max_val):
    return round(random.randint(min_val, max_val), 2)


def 获取图片坐标(name, scale_range=None):
    res = FindImages.find_template(R.img(name), scale_range=scale_range, confidence=IMG_CONFIDENCE)
    print(f"获取图片坐标--名字：{name}--坐标：{res}")
    return res

def 点击搜索框():
    搜索框ID = "nasa_slide_shoot_refresh_view"
    print(f"[搜索框] 用 HID 节点查找 ID={搜索框ID}，最多等待 8 秒")
    截止时间 = time.monotonic() + 8
    while time.monotonic() < 截止时间:
        节点列表 = Selector(6).id(f"^{搜索框ID}$").find_all() or []
        候选 = [节点 for 节点 in 节点列表 if 节点.visible and 节点.enabled]
        if len(候选) == 1 and time.monotonic() < 截止时间:
            区域 = 候选[0].rect
            x, y = 区域.centerX(), 区域.centerY()
            print(f"[搜索框] 唯一命中，HID 点击坐标=({x}, {y})")
            if not HID点击(x, y):
                print("[搜索框] HID 点击失败")
                return False
            time.sleep(生成随机数(3, 5))
            return True
        time.sleep(0.4)
    print(f"[搜索框] 未确认唯一可见节点，停止搜索：{搜索框ID}")
    return False


def 检测推荐页弹窗():
    """依次检查三种关闭按钮模板，每种只查一次。"""
    for 图片 in ("推荐页弹窗关闭按钮.png", "推荐页弹窗关闭按钮1.png", "推荐页弹窗关闭按钮2.png"):
        time.sleep(生成随机数(1, 2))
        坐标 = 获取图片坐标(图片)
        if 坐标:
            x, y = 坐标["center_x"], 坐标["center_y"]
            print(f"关闭推荐页弹窗：{图片}，坐标=({x}, {y})")
            return HID点击(x, y)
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
            if not 点击搜索框():
                return False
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
    return 精准查找文字(name, rect=适配区域(1, 162, 1020, 378), confidence=0.9)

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
    for _ in range(count):
        time.sleep(生成随机数(3, 5))
        检测推荐页弹窗()
        适配滑动(500 + 生成随机数(-8, 8), 1500 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 700 + 生成随机数(-8, 8), 生成随机数(800, 1000))


def 点击首页(版本):
    disp = Device.display()
    w = disp.widthPixels
    h = disp.heightPixels
    # 参考屏 1080x2400。正版点精选，极速版点首页
    shouye_rect = [
            适配横坐标(0, w),
            适配底部纵坐标(2183, h),
            适配横坐标(540, w),
            适配底部纵坐标(2383, h),
        ]
    检测推荐页弹窗()
    目标 = "首页" if 版本 == "极速版" else "精选"
    滑动x = w // 2
    起点y, 终点y = round(h * 0.78), round(h * 0.40)
    print(f"[点击首页] {版本}，目标「{目标}」，先上滑一次：({滑动x}, {起点y}) → ({滑动x}, {终点y})")
    if not HID滑动(滑动x, 起点y, 滑动x, 终点y):
        print("[点击首页] 上滑失败，停止当前步骤")
        return False
    time.sleep(0.8)

    左, 上, 右, 下 = shouye_rect
    print(f"[点击首页] 开始查找「{目标}」，底栏区域={shouye_rect}，最多等待15秒")
    上次命中 = None
    截止时间 = time.monotonic() + 15
    while time.monotonic() < 截止时间:
        节点列表 = Selector(6).desc(f"^{目标}$").clickable(True).find_all() or []
        坐标列表 = []
        for 节点 in 节点列表:
            if 节点.desc == 目标 and 节点.visible and 节点.enabled:
                x, y = 节点.rect.centerX(), 节点.rect.centerY()
                if 左 <= x < 右 and 上 <= y < 下:
                    坐标列表.append((x, y))
        命中 = (len(节点列表), tuple(坐标列表))
        if 命中 != 上次命中:
            print(f"[点击首页] 「{目标}」节点命中 {命中[0]} 个，底栏有效坐标={坐标列表}")
            上次命中 = 命中
        if len(坐标列表) == 1 and time.monotonic() < 截止时间:
            x, y = 坐标列表[0]
            print(f"HID 节点点击{目标}：({x}, {y})")
            if not HID点击(x, y):
                print(f"[点击首页] 「{目标}」点击失败")
                return False
            print(f"[点击首页] 已发送「{目标}」点击：({x}, {y})")
            time.sleep(生成随机数(1, 2))
            return True
        time.sleep(0.4)
    print(f"HID 节点等待超时：未在底栏确认唯一的「{目标}」")
    return False


def 返回精选页不点击():
    """通过 HID 节点确认推荐页底栏，未确认时最多按五次返回。"""
    显示 = Device.display()
    底栏右 = 适配横坐标(540, 显示.widthPixels)
    底栏上 = 适配底部纵坐标(2183, 显示.heightPixels)
    底栏下 = 适配底部纵坐标(2383, 显示.heightPixels)
    for 已回退 in range(MAX_BACK_RETURN_PAGE + 1):
        底栏节点 = {"精选": [], "首页": []}
        节点列表 = Selector(6).desc("^(精选|首页)$").clickable(True).find_all() or []
        for 节点 in 节点列表:
            if 节点.desc in 底栏节点 and 节点.visible and 节点.enabled:
                x, y = 节点.rect.centerX(), 节点.rect.centerY()
                if 0 <= x < 底栏右 and 底栏上 <= y < 底栏下:
                    底栏节点[节点.desc].append((x, y))

        for 名称, 坐标列表 in 底栏节点.items():
            if len(坐标列表) == 1:
                print(f"[返回推荐页] 已确认底栏「{名称}」，坐标={坐标列表[0]}，回退次数={已回退}")
                return True

        if 已回退 == MAX_BACK_RETURN_PAGE:
            break
        print(f"[返回推荐页] 底栏尚未确认，按返回 {已回退 + 1}/{MAX_BACK_RETURN_PAGE}")
        if not HID返回():
            print("[返回推荐页] HID 返回失败")
            return False
        time.sleep(生成随机数(2, 3))

    print(f"[返回推荐页] 已按返回 {MAX_BACK_RETURN_PAGE} 次，仍无法确认底栏")
    return False
