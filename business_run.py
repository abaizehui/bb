from ascript.android import system
from .recommend_video import 刷推荐页视频
from .video_tag import 搜索视频标签
from .live_tag import 搜索直播间标签
from .novel_tag import 搜索页小说
from .playlet_tag import 搜索页短剧
from .gouwu_tag import 搜索页购物, 刷推荐页购物视频
from .lele_buyu import 乐乐捕鱼启动
from .daka_buyu import 捕鱼大咖启动
from .kaibao import 开包启动

from .hid_helper import HID清理后台, HID滑动

import time
import random


def randomArea(min_val, max_val):
    return round(random.randint(min_val, max_val), 2)


def 执行业务流程(config):
    if config is None:
        print("配置为空，不执行业务")
        return


    panelList = config["panelList"]
    otherConfig = config["otherConfig"]
    无限循环开关 = otherConfig["infiniteLoop"]
    后台休息时长 = otherConfig["backgroundRestSec"]
    print("=====开始执行流程=====")
    time.sleep(randomArea(3, 5))  # 加长等待，留给HID通道完成初始化
    # 先清理后台
    HID清理后台()
    time.sleep(randomArea(2, 3))
    # 快手版本
    ksVersion = config["ksVersion"]

    # 外层判断是否无限循环
    print(f"模块:{config}")
    while True:
        # 遍历每一个模块：刷推荐页 / 搜索视频 / 搜索直播 / 游戏

        for panel in panelList:
            模块名称 = panel["panelName"]
            运行时长 = panel["runTimeSec"]
            运行内容名称 = panel["dramaName"]
            任务列表 = panel["tasks"]
            # 取出打开的任务

            开启任务数组 = []
            for t in 任务列表:
                if t["enable"] is True:
                    开启任务数组.append(t["name"])
            if len(开启任务数组) <= 0:
                print(f"模块[{模块名称}]没有开启任务，跳过")
                continue
            print(
                f"【{模块名称}】 需要执行：{开启任务数组}，该模块运行时长: {运行时长} "
            )
            # 根据模块名称调用对应函数

            try:
                if 模块名称 == "刷推荐页":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        刷推荐页视频(任务名, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))

                elif 模块名称 == "搜索视频":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        搜索视频标签(任务名, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))

                elif 模块名称 == "搜索直播":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        搜索直播间标签(任务名, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))

                elif 模块名称 == "小说":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        搜索页小说(运行内容名称, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))

                elif 模块名称 == "短剧":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        搜索页短剧(运行内容名称, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))
                
                elif 模块名称 == "购物":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        if 任务名 == "推荐页购物":
                            刷推荐页购物视频(运行内容名称, 运行时长, ksVersion)
                        else:
                            搜索页购物(运行内容名称, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))

                elif 模块名称 == "开包":
                    if not 打开快手(ksVersion):
                        print(f"【{模块名称}】应用未打开，跳过本模块")
                        continue
                    time.sleep(randomArea(5, 10))
                    开包启动(开启任务数组, 运行时长, ksVersion)
                    time.sleep(randomArea(5, 10))
                    HID清理后台()
                    time.sleep(randomArea(后台休息时长, 后台休息时长))

                elif 模块名称 == "游戏":
                    time.sleep(randomArea(5, 10))
                    for 任务名 in 开启任务数组:
                        if 任务名 == "乐乐捕鱼":
                            if not 打开捕鱼(任务名):
                                print(f"【{模块名称}】{任务名}未打开，跳过")
                                continue
                            time.sleep(randomArea(5, 10))
                            乐乐捕鱼启动(运行时长,'MSFC666,MSFC888,MSFC999,XCFL666,MN111,MN222,MN333,MN444,MN555,MN666,MN777,MN888,GB001')
                            time.sleep(randomArea(5, 10))
                            HID清理后台()
                            time.sleep(randomArea(后台休息时长, 后台休息时长))

                        if 任务名 == "捕鱼大咖":
                            if not 打开捕鱼(任务名):
                                print(f"【{模块名称}】{任务名}未打开，跳过")
                                continue
                            time.sleep(randomArea(5, 10))
                            捕鱼大咖启动(运行时长)
                            time.sleep(randomArea(5, 10))
                            HID清理后台()
                            time.sleep(randomArea(后台休息时长, 后台休息时长))
            except Exception as e:
                print(f"【模块 {模块名称} 执行异常】{str(e)}")
                continue

        # 判断要不要无限循环
        if 无限循环开关 is False:
            print("无限循环关闭，业务全部执行完成，退出")
            # 按下home按键
            time.sleep(randomArea(5, 10))
            HID清理后台()
            time.sleep(randomArea(后台休息时长, 后台休息时长))
            break
        else:
            print("无限循环中,1分钟后继续下一轮")
            time.sleep(randomArea(60, 80))


def 读取前台包名():
    # current_appinfo 在这台机上会返回 None，不能用来判断是否打开
    try:
        pkg = system.get_foreground_app()
        print(f"pkg:{pkg}")
        if pkg:
            return str(pkg).strip()
    except Exception as e:
        print("get_foreground_app异常：" + str(e))
    try:
        info = Device.current_appinfo()
        if info and info.packageName:
            return str(info.packageName).strip()
    except Exception:
        pass
    return None


def 启动应用(包名):
    print("准备启动：", 包名)
    if 包名 is None:
        print("包名为空,无法指令启动")
        return False
    try:
        for i in range(5):
            time.sleep(randomArea(3, 5))
            system.open(包名)
            前台 = None
            for _ in range(8):
                time.sleep(1)
                前台 = 读取前台包名()
                if 前台 == 包名:
                    print(f"打开应用成功，前台:{前台}")
                    return True
            print(f"第{i + 1}次未打开，当前前台:{前台}，重新打开")
        print("打开应用失败，已重试3次")
        return False
    except Exception as e:
        print("异常抛出：" + str(e))
        return False

def 打开快手(ksVersion):
    if ksVersion == "正版":
        return 启动应用("com.smile.gifmaker")
    if ksVersion == "极速版":
        return 启动应用("com.kuaishou.nebula")
    print(f"未知快手版本:{ksVersion}")
    return False


def 打开捕鱼(name):
    if name == "乐乐捕鱼":
        return 启动应用("com.youkuss.catchfish")
    if name == "捕鱼大咖":
        return 启动应用("com.youkushengshi.buyudaka")
    print(f"未知捕鱼应用:{name}")
    return False