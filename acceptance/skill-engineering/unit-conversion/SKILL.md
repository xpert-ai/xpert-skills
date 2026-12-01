---
name: deterministic-unit-conversion
description: 将十进制毫米换算为米和厘米并保留六位小数，用于技能工程的第二个原生验收包。仅用于明确的长度换算任务。
---

# 长度换算

将形如 `{"millimeters":"1234.567"}` 的 JSON 传给本包 `scripts/convert.py` 标准输入。
从技能文件所在目录运行 `python3 scripts/convert.py`，原样报告返回的米数和厘米数。
本技能使用十进制计算；不要改用浮点数心算。无效输入返回明确错误。
