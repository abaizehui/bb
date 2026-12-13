"""项目统一的屏幕文字查找入口。"""

import re
import time

from ascript.android.screen import Ocr


def 初始化OCR():
    """项目启动时把 AScript 的全局默认引擎设为 Paddle。"""
    Ocr.set_engine("paddle")


def 普通查找文字(文字, *, rect, confidence=0.8):
    """只识别一帧，返回首个包含目标文字的结果，找不到时返回 None。"""
    目标 = 文字.strip()
    if not 目标:
        return None
    开始识别 = time.monotonic()
    结果列表 = Ocr.paddleocr(rect=rect, pattern=re.escape(目标), confidence=confidence) or []
    命中 = next((结果 for 结果 in 结果列表 if 目标 in 结果.text), None)
    耗时 = time.monotonic() - 开始识别
    日志 = f"[普通OCR] 查找「{目标}」 区域={rect} 耗时={耗时:.2f}秒"
    if 命中 is None:
        print(f"{日志} 未命中")
    else:
        print(f"{日志} 命中「{命中.text}」 坐标=({命中.center_x}, {命中.center_y})")
    return 命中


def 精准查找文字(文字, *, rect, timeout=3, confidence=0.8):
    """用 Paddle 正则识别，连续两帧唯一匹配且位置稳定时才返回。"""
    目标 = 文字.strip()
    if not 目标 or len(rect) != 4 or rect[0] >= rect[2] or rect[1] >= rect[3]:
        raise ValueError("精准查找需要非空文字和有效的搜索区域")
    if timeout <= 0:
        raise ValueError("等待时间必须大于零")

    截止时间 = time.monotonic() + timeout
    左, 上, 右, 下 = rect
    上一坐标 = None
    while time.monotonic() < 截止时间:
        开始识别 = time.monotonic()
        结果列表 = Ocr.paddleocr(rect=rect, pattern=re.escape(目标), confidence=confidence) or []
        匹配 = [
            {"text": 结果.text, "center_x": 结果.center_x, "center_y": 结果.center_y}
            for 结果 in 结果列表 if 目标 in 结果.text
        ]
        耗时 = time.monotonic() - 开始识别
        print(f"OCR「{目标}」本次耗时 {耗时:.2f} 秒，候选={匹配}")
        本次坐标 = None
        # 先判断文字是否唯一，再检查坐标，避免把重复文字误判成唯一。
        if len(匹配) == 1:
            结果 = 匹配[0]
            x, y = 结果["center_x"], 结果["center_y"]
            if 左 <= x < 右 and 上 <= y < 下:
                本次坐标 = (x, y)
                if 上一坐标 is not None and (
                    abs(x - 上一坐标[0]) <= 8 and abs(y - 上一坐标[1]) <= 8
                    and time.monotonic() < 截止时间
                ):
                    return 结果
        上一坐标 = 本次坐标
        剩余时间 = 截止时间 - time.monotonic()
        if 剩余时间 > 0:
            time.sleep(min(0.4, 剩余时间))

    print(f"OCR等待超时：未在 {rect} 确认唯一且稳定的文字「{目标}」")
    return None
