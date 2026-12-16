import json
import os
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path
from urllib.parse import quote

import win32gui

from confirm import confirm


def visible(part):
    hits = []

    def collect(h, _):
        title = win32gui.GetWindowText(h)
        if win32gui.IsWindowVisible(h) and (
            title in ("计算器", "Calculator")
            if part == "计算器"
            else part in title and title.endswith(("Notepad", "记事本"))
        ):
            hits.append(h)

    win32gui.EnumWindows(collect, None)
    return bool(hits)


def ordinary_search(text):
    return bool(
        re.fullmatch(r"[\u4e00-\u9fffA-Za-z0-9 +.×-]{1,40}", text)
        and not re.search(
            r"\d{7}|密码|验证码|密钥|地址|身份证|电话|账号|银行卡|住址|登录|token|secret|password",
            text,
            re.I,
        )
    )


def run(action, text):
    if not isinstance(action, str) or not isinstance(text, str):
        return "未执行：操作与内容必须为文字。"
    if action == "status":
        return "LuckyDive 已加载：本地便签、计算器、京东和淘宝搜索。"
    prompt = None
    if action == "compare" and 0 < len(text.strip()) <= 60 and text.isprintable():
        if not ordinary_search(text.strip()):
            prompt = "将关键词发给京东和淘宝"
    elif action == "note" and text.strip() and len(text) <= 20000:
        prompt = "新建便签并打开记事本"
    elif action in ("note", "notepad") and not text.strip():
        action = "notepad"
    elif action != "calculator":
        return "未执行：请检查操作名称、正文或商品关键词。"
    if prompt and not confirm(prompt, text):
        return "已取消，未执行。"
    if action == "compare":
        for base in [
            "https://search.jd.com/Search?keyword=",
            "https://s.taobao.com/search?q=",
        ]:
            os.startfile(base + quote(text.strip(), safe=""))
        return "已向默认浏览器提交两个搜索网址，尚未核实页面内容。"
    root = Path(os.environ["SystemRoot"]) / "System32"
    if action == "notepad":
        subprocess.Popen(
            [str(root / "notepad.exe")],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return "已请求 Windows 打开记事本，未写入内容。"
    if action == "note":
        directory = Path(os.environ["LOCALAPPDATA"]) / "LuckyDive" / "Notes"
        directory.mkdir(parents=True, exist_ok=True)
        file = directory / (
            "便签-"
            + time.strftime("%Y%m%d-%H%M%S")
            + "-"
            + uuid.uuid4().hex[:5]
            + ".txt"
        )
        with file.open("x", encoding="utf-8-sig", newline="") as f:
            f.write(text)
        if file.read_bytes().decode("utf-8-sig") != text:
            raise IOError("内容写入异常")
        subprocess.Popen(
            [str(root / "notepad.exe"), str(file)],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        target = file.stem
        result = "内容已写入并读回：" + str(file)
    else:
        subprocess.Popen(
            [str(root / "calc.exe")],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        target = "计算器"
        result = "已请求启动计算器"
    for _ in range(30):
        if visible(target):
            return result + "；已检测到对应窗口。"
        time.sleep(0.2)
    return result + "；尚未检测到对应窗口。"


if __name__ == "__main__":
    print(run(**json.load(sys.stdin)))
