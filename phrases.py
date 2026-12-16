"""Local draft shortcuts shared with LuckyDive Touch. No actions or network calls."""

import os
import re
import subprocess
from pathlib import Path

DEFAULTS = {
    "先看方案": "请先给我一个可执行的方案，等我确认后再动手。",
    "继续": "请继续上一步，完成后告诉我结果。",
    "查遗漏": "请检查有没有遗漏的要求、风险和需要验证的地方。",
    "做总结": "请总结已完成的工作、待解决的问题和下一步。",
}


def phrase_path():
    return Path(os.environ["LOCALAPPDATA"]) / "LuckyDive" / "phrases.txt"


def load_phrases(path=None):
    if path is None:
        path = phrase_path()
    try:
        with path.open("rb") as source:
            data = source.read(16385)
        if len(data) > 16384:
            return DEFAULTS
        lines = data.decode("utf-8-sig").replace("\r", "\n").split("\n")
    except (OSError, UnicodeError):
        return DEFAULTS
    phrases = {}
    for line in lines:
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip()
        if not (1 <= len(key) <= 6 and all(ord(c) <= 0xFFFF and (c.isalpha() or c.isdecimal()) for c in key)):
            continue
        if not value or len(value.encode("utf-16-le")) > 1000:
            continue
        if re.search(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]", value):
            continue
        phrases.setdefault(key, value)
        if len(phrases) == 4:
            break
    return phrases or DEFAULTS


def expand_draft(text, phrases):
    # A whole utterance only. Never rewrite a mention inside normal dictation.
    match = re.fullmatch(r"短语[\s，,、:：。]*([^\s，,、:：。.!！?？]+)[。.!！]?", text)
    return phrases.get(match[1], text) if match else text


def create_example(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8-sig") as output:
            print("# LuckyDive · 每行 名称=正文，前四条有效。名称 1–6 个汉字或字母数字；正文最多 500 字，限单行。", file=output)
            for key, value in DEFAULTS.items():
                print(f"{key}={value}", file=output)
    except FileExistsError:
        pass


if __name__ == "__main__":
    path = phrase_path()
    create_example(path)
    editor = Path(os.environ["SystemRoot"]) / "System32" / "notepad.exe"
    subprocess.Popen([str(editor), str(path)])
