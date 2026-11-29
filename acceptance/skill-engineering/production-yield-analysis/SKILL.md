---
name: production-yield-analysis
description: 统计给定报告区间内各工厂的生产检验良率，解释检验量、合格量、零分母和时间边界。适用于隔离的质量周报验收数据，不适用于会议纪要或无关文案任务。
---

# 生产良率分析

先读取同包 `references/spec.md`，核对输入字段与报告范围。
用本包 `scripts/yield.py` 处理用户提供的 JSON：

```sh
python3 scripts/yield.py < report-input.json
```

相对路径均相对于本技能文件目录。保留脚本输出中的报告区间、时区和数据版本。
解释每个工厂的合格数量、检验数量和良率；无有效分母时保留“无有效检验数据”。
不要将工具读取成功称为业务结果验证通过。缺失输入时请用户补充，不虚构生产数据。
