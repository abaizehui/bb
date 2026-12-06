# live_tag.py 搜索直播间标签
from ascript.android.system import R
from ascript.android.screen import Ocr
from ascript.android.screen import FindImages
from ascript.android.system import Device

# 导入HID硬件封装
from .hid_helper import HID点击, HID滑动, HID返回, HID输入文本, HID清空输入框, HID粘贴
from .ks_common import 随机滑动视频, 点击首页, 返回精选页, 返回精选页不点击, 生成随机数, 适配区域, 适配点击, 适配滑动, 适配横向偏移, 获取图片坐标, 点击搜索框, 搜索关键字, 搜索页菜单坐标,搜索页菜单

import random
import re
import time
import json

MAX_RETRY_CLICK_SEARCH = 8
MAX_RETRY_BACK_LIVE_PAGE = 10
OCR_CONFIDENCE_HIGH = 0.8
OCR_CONFIDENCE_MID = 0.8
IMG_CONFIDENCE = 0.8
POP_IMG_CONFIDENCE = 0.8


def randomUniform(min, max):
    return round(random.uniform(min, max), 2)


def 概率(name, rate=10):
    hit = random.randint(1, 100) <= rate
    print(f"{name},是否命中:{hit}")
    return hit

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
    return False

def 检测目标直播间(name):
    Ocr.set_engine("paddle")
    res = Ocr.find(name, rect=适配区域(13, 6, 710, 314), mode=None, binary=-1, confidence=OCR_CONFIDENCE_HIGH, image=None)
    return bool(res)

def 连续滑动(x1, y1, x2, y2, count=3):
    for i in range(count):
        sx1 = x1 + 生成随机数(10,30)
        sy1 = y1 + 生成随机数(10,30)
        sx2 = x2 + 生成随机数(20,40)
        sy2 = y2 + 生成随机数(20,45)
        # HID滑动
        适配滑动(sx1, sy1, sx2, sy2)
        time.sleep(生成随机数(2,3))

def 返回直播页():
    back_cnt = 0
    while back_cnt < MAX_RETRY_BACK_LIVE_PAGE:
        result = 搜索页菜单坐标("直播")
        if result:
            print("---返回直播页---")
            return True
        HID返回()
        back_cnt +=1
        time.sleep(生成随机数(2,3))
    return False

def 检测直播间弹窗并关闭():
    tankuang = FindImages.find_template(R.img("直播间关闭弹框按钮.png"), rect=适配区域(10, 400, 1080, 2200), confidence=POP_IMG_CONFIDENCE)
    if tankuang:
        print("检测到直播间弹窗,关闭弹窗")
        HID点击(tankuang["center_x"],tankuang["center_y"])
        return True
    tankuang1 = FindImages.find_template(R.img("直播间关闭弹框按钮A.png"), rect=适配区域(10, 400, 1080, 2200), confidence=POP_IMG_CONFIDENCE)
    if tankuang1:
        print("检测到直播间弹窗,关闭弹窗")
        HID点击(tankuang1["center_x"],tankuang1["center_y"])
        return True
    tankuang2 = FindImages.find_template(R.img("直播间关闭弹框按钮B.png"), rect=适配区域(10, 400, 1080, 2200), confidence=POP_IMG_CONFIDENCE)
    if tankuang2:
        print("检测到直播间弹窗,关闭弹窗")
        HID点击(tankuang2["center_x"],tankuang2["center_y"])
        return True
    tankuang3 = FindImages.find_template(R.img("直播间关闭弹框按钮C.png"), rect=适配区域(10, 400, 1080, 2200), confidence=POP_IMG_CONFIDENCE)
    if tankuang3:
        print("检测到直播间弹窗,关闭弹窗")
        HID点击(tankuang3["center_x"],tankuang3["center_y"])
        return True
    tankuang4 = FindImages.find_template(R.img("直播间关闭弹框按钮D.png"), rect=适配区域(10, 400, 1080, 2200), confidence=POP_IMG_CONFIDENCE)
    if tankuang4:
        print("检测到直播间弹窗,关闭弹窗")
        HID点击(tankuang4["center_x"],tankuang4["center_y"])
        return True
    tankuang5 = FindImages.find_template(R.img("直播间关闭弹框按钮E.png"), rect=适配区域(10, 400, 1080, 2200), confidence=POP_IMG_CONFIDENCE)
    if tankuang5:
        print("检测到直播间弹窗,关闭弹窗")
        HID点击(tankuang5["center_x"],tankuang5["center_y"])
        return True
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


def 直播间点赞():
    count = 生成随机数(130,160)
    print(f"直播间点赞数量：{count/2}")
    for i in range(count):
        time.sleep(randomUniform(0.03,0.06))
        适配点击(生成随机数(80,380), 生成随机数(560,880), 打印=False)
    print("直播间点赞数量完成")

def 直播间评论(target_text):
    res = None
    fenxiang = FindImages.find_template(R.img("直播间三个点按钮.png"), rect=适配区域(0, 2220, 150, 2350), confidence=0.7)
    if fenxiang:
        res = fenxiang

    if not res:
        return False
        
    HID点击(res["center_x"] + 适配横向偏移(250), res["center_y"])
    time.sleep(生成随机数(1,2))
    HID粘贴()
    time.sleep(生成随机数(1,2))
    fasong = FindImages.find_template(R.img("直播间发送按钮.png"), rect=适配区域(558,980,1080,1892), confidence=0.7)
    if fasong:
        HID点击(fasong["center_x"], fasong["center_y"])
        time.sleep(生成随机数(3, 5))
        return True
    fasong1 = FindImages.find_template(R.img("直播间发送按钮1.png"), rect=适配区域(558,980,1080,1892), confidence=0.7)
    if fasong1:
        HID点击(fasong1["center_x"], fasong1["center_y"])
        time.sleep(生成随机数(3, 5))
        return True
    fasong2 = FindImages.find_template(R.img("直播间发送按钮2.png"), rect=适配区域(558,980,1080,1892), confidence=0.7)
    if fasong2:
        HID点击(fasong2["center_x"], fasong2["center_y"])
        time.sleep(生成随机数(3, 5))
        return True
    print("直播间评论：未识别发送按钮，评论发送失败")
    return False

def 点击小手柄():
    for a in range(3):
        time.sleep(1)
        shoubing = FindImages.find_template(R.img("直播间小手柄按钮.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if shoubing:
            HID点击(shoubing["center_x"], shoubing["center_y"])
            return True
        
        lingdang = FindImages.find_template(R.img("直播间小铃铛按钮.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        if lingdang:
            HID点击(lingdang["center_x"], lingdang["center_y"])
            return True
    return False

def 直播间小手柄():

    if 点击小手柄():
        time.sleep(生成随机数(2, 3))
        yingyong = FindImages.find_template(R.img("直播间卡片-应用信息.png"), scale_range=[0.8, 1.2], confidence=IMG_CONFIDENCE)
        print(f"---应用信息---{yingyong}")
        if yingyong:
            连续滑动(1000, 1000, 130, 830)
        time.sleep(生成随机数(5, 10))
        for a in range(3):
            time.sleep(生成随机数(2, 3))
            检测直播间弹窗并关闭()
        return True
    return False

def 进入直播间(name):
    try:
        time.sleep(生成随机数(5,10))
        if not 检测目标直播间(name):
            print(f"检测到非目标直播间，直接返回")
            return False
            
        count = 生成随机数(3,5)
        print(f"---进入直播间:{name}, 循环操作：{count}次")
        for i in range(count):
            time.sleep(生成随机数(60,100))
            检测直播间弹窗并关闭()
            直播间点赞()
            time.sleep(生成随机数(60,100))
            检测直播间弹窗并关闭()
             # 上层业务
            pinglun = ["主播辛苦了", "不错不错不错", "技术主播好厉害", "厉害了我的哥", "支持支持支持主播", "我来下载了"]
            one = random.choice(pinglun)
            time.sleep(生成随机数(3,5))
            直播间评论(HID输入文本(one))
            time.sleep(生成随机数(60,100))
            检测直播间弹窗并关闭()
            直播间小手柄()
            time.sleep(生成随机数(60,100))
            检测直播间弹窗并关闭()
            time.sleep(生成随机数(60,100))
            检测直播间弹窗并关闭()
            time.sleep(生成随机数(60,100))
            检测直播间弹窗并关闭()
            print(f"---直播间循环操作：{i+1}次---")
        print(f"[{name}] 直播间完成活跃")
        return True
    except Exception as e:
        print(f"进入直播间[{name}]内部异常 {str(e)}")
        return False

def 访问直播主播(anchor_config, max_loop=5, global_start_ts=None, global_timeout_sec=None):

    todo_tasks = {idx: cfg for idx, cfg in enumerate(anchor_config)}
    total_task = len(todo_tasks)
    count = 0
    print(f"【直播间访问】初始化，总任务数:{total_task}，待处理列表: {[v['name'] for v in todo_tasks.values()]}")
    while todo_tasks:
        # 新增全局超时判断
        if global_start_ts is not None and global_timeout_sec is not None:
            if time.time() - global_start_ts >= global_timeout_sec:
                print(f"【直播间访问结束】")
                break
        count += 1
        print(f"\n-------- 第 {count}/{max_loop} 轮扫描 --------")
        loop_tasks = list(todo_tasks.items())
        for task_id, cfg in loop_tasks:
            an_name = cfg["name"]
            an_img = cfg["img"]
            pre_min, pre_max = cfg["pre_click_sleep"]
            stay_min, stay_max = cfg["stay_sleep"]
            post_sleep = cfg.get("post_sleep")
            if task_id not in todo_tasks:
                continue
            try:
                time.sleep(生成随机数(1,2))
                pos = 获取图片坐标(an_img, [0.8, 1.2])
                if not pos:
                    print(f"[{an_name}] 本轮未识别到图片，跳过")
                    continue
                pre_t = 生成随机数(pre_min, pre_max)
                print(f"[{an_name}] 点击前延时 {pre_t}s")
                time.sleep(pre_t)
                print(f"[{an_name}] 识别成功，点击进入直播间")
                HID点击(pos["center_x"], pos["center_y"])
                is_match = 进入直播间(an_name)
                if is_match:
                    todo_tasks.pop(task_id)
                    print(f"[{an_name}] 对标直播间执行完成，移出待处理队列")
                    stay_t = 生成随机数(stay_min, stay_max)
                    print(f"[{an_name}] 直播间停留 {stay_t}s")
                    time.sleep(stay_t)
                    返回直播页()
                    if post_sleep is not None:
                        post_min, post_max = post_sleep
                        post_t = 生成随机数(post_min, post_max)
                        print(f"[{an_name}] 后置延时 {post_t}s")
                        time.sleep(post_t)
                else:
                    print(f"[{an_name}] 不是对标直播间，立即回退")
                    返回直播页()
            except Exception as e:
                print(f"[{an_name}] 执行发生异常: {str(e)}，本轮跳过，任务保留待下一轮", flush=True)
                continue
        remain_cnt = len(todo_tasks)
        finish_cnt = total_task - remain_cnt
        sleep_2_5 = 生成随机数(2, 5)
        print(f"本轮结束间隔休眠 {sleep_2_5}s")
        time.sleep(sleep_2_5)
        适配滑动(400 + 生成随机数(-8, 8), 2000 + 生成随机数(-8, 8), 600 + 生成随机数(-8, 8), 400 + 生成随机数(-8, 8), 生成随机数(1500, 1600))
        remain_names = [v["name"] for v in todo_tasks.values()]
        print(f"本轮统计：完成{finish_cnt} / 剩余待处理{remain_cnt}，剩余列表：{remain_names}")
        if not todo_tasks:
            print("【直播间】所有任务执行完毕，正常退出")
            break
        if count >= max_loop:
            print(f"【直播间】达到最大循环次数{max_loop}，强制结束，未处理任务：{remain_names}")
            break

def 捕鱼大咖逻辑(global_start_ts, global_timeout_sec):
    anchor_config = [
        {"name":"捕鱼大咖","img":"直播页捕鱼大咖.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"捕鱼大咖-老六","img":"直播页捕鱼大咖-老六.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"捕鱼大咖-二鬼","img":"直播页捕鱼大咖-二鬼.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"捕鱼大咖-强子","img":"直播页捕鱼大咖-强子.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
    ]
    访问直播主播(anchor_config, max_loop=5, global_start_ts=global_start_ts, global_timeout_sec=global_timeout_sec)


def 鱼乐达人逻辑(global_start_ts, global_timeout_sec):
    anchor_config = [
        {"name":"鱼乐达人","img":"直播页鱼乐达人.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"捕鱼三人行","img":"直播页捕鱼三人行.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"捕鱼王","img":"直播页捕鱼三人行.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"鱼乐开心果","img":"直播页鱼乐开心果.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
    ]
    访问直播主播(anchor_config, max_loop=5, global_start_ts=global_start_ts, global_timeout_sec=global_timeout_sec)


def 乐乐捕鱼逻辑(global_start_ts, global_timeout_sec):
    anchor_config = [
        {"name":"乐乐捕鱼","img":"直播页乐乐捕鱼官方账号.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},
        {"name":"捕鱼老孽","img":"直播页捕鱼老孽.png","pre_click_sleep":(5,10),"stay_sleep":(5,10),"post_sleep":(5,10)},

    ]
    访问直播主播(anchor_config, max_loop=5, global_start_ts=global_start_ts, global_timeout_sec=global_timeout_sec)



def 搜索页观看直播(name, global_start_ts, global_timeout_sec):
    # 进入业务前先判断全局超时
    if time.time() - global_start_ts >= global_timeout_sec:
        print(f"搜索页观看直播到达设定时长{global_timeout_sec}s，直接退出")
        return
    if name == "捕鱼大咖":
        捕鱼大咖逻辑(global_start_ts, global_timeout_sec)
    elif name == "鱼乐达人":
        鱼乐达人逻辑(global_start_ts, global_timeout_sec)
    elif name == "乐乐捕鱼":
        乐乐捕鱼逻辑(global_start_ts, global_timeout_sec)
    print("搜索页观看直播间结束")


def 搜索直播间标签(name,run_time_sec: int, ksVersion):
    print(f"搜索直播间标签启动，设定总运行时长:{run_time_sec}秒")
    global_start = time.time()
    time.sleep(生成随机数(5, 10))
    点击首页(ksVersion)
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(3, 5))
    HID清空输入框()
    HID输入文本(name)
    time.sleep(生成随机数(2, 3))
    点击搜索框()
    time.sleep(生成随机数(2, 3))
    搜索关键字(name)
    time.sleep(生成随机数(3, 5))
    搜索页菜单("直播")
    time.sleep(生成随机数(3, 5))
    # 把全局时间上下文传入
    搜索页观看直播(name, global_start, run_time_sec)
    time.sleep(生成随机数(3, 5))
    返回精选页不点击()
    time.sleep(生成随机数(3, 5))
    随机滑动视频()
    time.sleep(生成随机数(5, 10))
    print("--养直播间标签完成--")
