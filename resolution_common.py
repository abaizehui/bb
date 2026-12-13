"""把参考屏或识别图上的位置换成手机上的实际像素。

用法示例：
    手机 = 分辨率适配(720, 1600)  # 真机也可用 分辨率适配.从设备()
    手机.适配点(540, 1200)        # 竖屏参考图上的中心 → (360, 800)
    手机.适配区域(0, 0, 1080, 1200)  # 参考图的上半屏 → [0, 0, 720, 800]
    手机.识别点转屏幕(216, 384, (432, 768))  # 缩小截图的中心 → (360, 800)

返回的点可以直接传给 HID点击。原屏找图已返回设备像素时，直接使用其结果。
所有矩形都按 (左, 上, 右, 下) 填写，右、下可以等于画面宽、高。
"""

参考竖屏 = (1080, 2400)
参考横屏 = (2400, 1080)


class 分辨率适配:
    """保存同一方向下的屏幕尺寸和可选内容区。

    内容区使用设备像素，用于排除导航栏或游戏黑边。省略时使用整屏。
    参考尺寸默认随屏幕方向选择，也可以指定模板采集时的画面尺寸。
    """

    def __init__(self, 屏幕宽, 屏幕高, *, 内容区=None, 参考尺寸=None):
        if 屏幕宽 <= 0 or 屏幕高 <= 0:
            raise ValueError("屏幕尺寸必须大于零")

        self.屏幕尺寸 = (屏幕宽, 屏幕高)
        if 参考尺寸 is None:
            参考尺寸 = 参考横屏 if 屏幕宽 > 屏幕高 else 参考竖屏
        self.参考尺寸 = 参考尺寸
        参考宽, 参考高 = self.参考尺寸
        if 参考宽 <= 0 or 参考高 <= 0:
            raise ValueError("参考尺寸必须大于零")

        self.内容区 = (0, 0, 屏幕宽, 屏幕高) if 内容区 is None else tuple(内容区)
        左, 上, 右, 下 = self.内容区
        if not (0 <= 左 < 右 <= 屏幕宽 and 0 <= 上 < 下 <= 屏幕高):
            raise ValueError("内容区必须是屏幕内的非空矩形")

        self.横向比例 = (右 - 左) / 参考宽
        self.纵向比例 = (下 - 上) / 参考高

    @classmethod
    def 从设备(cls, **选项):
        """读取当前设备尺寸。切换横竖屏后应重新创建实例。"""
        屏宽, 屏高 = 取分辨率()
        return cls(屏宽, 屏高, **选项)

    def _换算(self, x, y, 锚点):
        左, 上, _, 下 = self.内容区
        _, 参考高 = self.参考尺寸
        if 锚点 == "比例":
            实际y = 上 + y * self.纵向比例
        elif 锚点 == "顶部":
            实际y = 上 + y * self.横向比例
        elif 锚点 == "底部":
            实际y = 下 - (参考高 - y) * self.横向比例
        else:
            raise ValueError("锚点必须为比例、顶部或底部")
        return 左 + x * self.横向比例, 实际y

    def 适配点(self, x, y, *, 锚点="比例"):
        """顶部和底部锚点按内容区宽度缩放距边缘的距离。"""
        实际x, 实际y = self._换算(x, y, 锚点)
        左, 上, 右, 下 = self.内容区
        return min(max(round(实际x), 左), 右 - 1), min(max(round(实际y), 上), 下 - 1)

    def 适配区域(self, 左, 上, 右, 下, *, 锚点="比例"):
        """换算 OCR 或找图区域，返回裁到内容区内的边界。"""
        if 左 >= 右 or 上 >= 下:
            raise ValueError("参考区域必须是非空矩形")
        x1, y1 = self._换算(左, 上, 锚点)
        x2, y2 = self._换算(右, 下, 锚点)
        内容左, 内容上, 内容右, 内容下 = self.内容区
        区域 = [
            max(内容左, round(x1)), max(内容上, round(y1)),
            min(内容右, round(x2)), min(内容下, round(y2)),
        ]
        if 区域[0] >= 区域[2] or 区域[1] >= 区域[3]:
            raise ValueError("换算后的区域在内容区内没有有效像素")
        return 区域

    def 适配偏移(self, dx, dy):
        """换算相对找图中心的偏移量，不叠加内容区原点。"""
        return round(dx * self.横向比例), round(dy * self.纵向比例)

    def 识别点转屏幕(self, x, y, 图像尺寸, *, 截图区域=None):
        """将缩放后的识别图坐标映射回设备屏幕。

        截图区域是识别图缩放前在设备上的实际像素矩形，默认是整屏。
        若识别图来自先裁剪再缩放的截图，传入裁剪前对应的设备矩形。
        """
        图宽, 图高 = 图像尺寸
        if not (0 <= x < 图宽 and 0 <= y < 图高):
            raise ValueError("识别点必须在有效图像范围内")

        屏宽, 屏高 = self.屏幕尺寸
        左, 上, 右, 下 = (0, 0, 屏宽, 屏高) if 截图区域 is None else 截图区域
        if not (0 <= 左 < 右 <= 屏宽 and 0 <= 上 < 下 <= 屏高):
            raise ValueError("截图区域必须是屏幕内的非空矩形")

        # 先算识别点在小图里的相对位置，例如 (0.5, 0.5) 表示正中间。
        横向位置 = x / 图宽
        纵向位置 = y / 图高

        # 在原截图区域里找同样的相对位置，再加上区域左上角的屏幕坐标。
        实际x = 左 + 横向位置 * (右 - 左)
        实际y = 上 + 纵向位置 * (下 - 上)

        # 四舍五入后也要落在截图范围内的最后一个像素以内。
        点击x = min(round(实际x), 右 - 1)
        点击y = min(round(实际y), 下 - 1)
        return 点击x, 点击y


# 现有业务使用的坐标函数。保留原有的参考尺寸、边距和边界规则。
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
    from ascript.android.system import Device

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
