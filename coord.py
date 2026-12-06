from ascript.android.system import Device


def 适配横坐标(参考x, w):
    return int(round(参考x * w / 1080.0))


def 适配偏移纵坐标(参考y, h):
    # 相对某个已识别点的上下偏移，按高度比例缩放，不加顶部那 40 像素
    return int(round(参考y * h / 2400.0))


def 适配底部纵坐标(参考y, h):
    # 底部栏贴着屏幕下沿，保持和 2400 高时相同的底边距
    return int(round(h - (2400 - 参考y)))


def 适配顶部纵坐标(参考y, h):
    # 1080x2400 顶部按钮不能按整屏高度缩小。
    # 搜索框实测：2400 高 y=129，2340 高 y=166，比 y*h/2400 大约低 40 像素。
    比例y = 参考y * h / 2400.0
    偏低 = 166 - 129 * 2340 / 2400.0
    修正 = (2400 - h) * 偏低 / 60.0
    return int(round(比例y + 修正))


def 取分辨率():
    disp = Device.display()
    return disp.widthPixels, disp.heightPixels


def 适配纵坐标(参考y, h):
    # 参考屏 1080x2400 上的绝对纵坐标。底部操作栏贴下沿，其余位置用顶部实测修正。
    if 参考y >= 2110:
        y = 适配底部纵坐标(参考y, h)
    else:
        y = 适配顶部纵坐标(参考y, h)
    if y < 0:
        return 0
    if y > h - 1:
        return h - 1
    return int(y)


def 适配点(参考x, 参考y, w=None, h=None):
    if w is None or h is None:
        w, h = 取分辨率()
    return 适配横坐标(参考x, w), 适配纵坐标(参考y, h)


def _限制(值, 上限):
    if 值 < 0:
        return 0
    if 值 > 上限:
        return 上限
    return int(值)


def 适配区域(左, 上, 右, 下, w=None, h=None):
    if w is None or h is None:
        w, h = 取分辨率()
    if (上 + 下) / 2.0 >= 2110:
        上2 = 适配底部纵坐标(上, h)
        下2 = 适配底部纵坐标(下, h)
    else:
        上2 = 适配顶部纵坐标(上, h)
        下2 = 适配顶部纵坐标(下, h)
    左2 = _限制(适配横坐标(左, w), w)
    右2 = _限制(适配横坐标(右, w), w)
    上2 = _限制(上2, h)
    下2 = _限制(下2, h)
    if 左2 > 右2:
        左2, 右2 = 右2, 左2
    if 上2 > 下2:
        上2, 下2 = 下2, 上2
    return [左2, 上2, 右2, 下2]


def 适配横向偏移(像素, w=None):
    if w is None:
        w, _ = 取分辨率()
    return 适配横坐标(像素, w)


def 适配纵向偏移(像素, h=None):
    if h is None:
        _, h = 取分辨率()
    return 适配偏移纵坐标(像素, h)


def 适配横屏横坐标(参考x, w):
    return _限制(int(round(参考x * w / 2400.0)), w - 1)


def 适配横屏纵坐标(参考y, h):
    return _限制(int(round(参考y * h / 1080.0)), h - 1)


def 适配横屏点(参考x, 参考y, w=None, h=None):
    if w is None or h is None:
        w, h = 取分辨率()
    return 适配横屏横坐标(参考x, w), 适配横屏纵坐标(参考y, h)


def 适配横屏区域(左, 上, 右, 下, w=None, h=None):
    if w is None or h is None:
        w, h = 取分辨率()
    左2 = _限制(int(round(左 * w / 2400.0)), w)
    右2 = _限制(int(round(右 * w / 2400.0)), w)
    上2 = _限制(int(round(上 * h / 1080.0)), h)
    下2 = _限制(int(round(下 * h / 1080.0)), h)
    if 左2 > 右2:
        左2, 右2 = 右2, 左2
    if 上2 > 下2:
        上2, 下2 = 下2, 上2
    return [左2, 上2, 右2, 下2]
