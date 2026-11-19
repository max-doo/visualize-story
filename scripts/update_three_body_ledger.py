#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Updates test_outputs/three_body/plot_ledger.md to SOP V3.1 Specification.
"""

import json
from pathlib import Path

def update_plot_ledger():
    json_path = Path("test_outputs/three_body/story_data.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    dossier = data["bookDossier"]
    chapters = data["chapters"]

    ledger_path = Path("test_outputs/three_body/plot_ledger.md")
    with open(ledger_path, "r", encoding="utf-8") as f:
        old_content = f.read()

    # Create Phase -1 section
    ci = dossier["controllingIdea"]
    p_minus_1 = f"""# 《《三体》全三部：地球往事·黑暗森林·死神永生》结构化剧情账本 (Canonical Plot Ledger)

> **版本规格**：SOP V3.1 全链路生产级版本（Phase -1 宏观蓝图先行注入 + Phase 0 双轨 Chain-of-Density 16章高密微缩散文 + DIMENSION-5 全书全景深度解读 + 51 个核心叙事节拍跨章伏笔闭环）

---

## -1. 全局宏观意向蓝图先行提取 (Macro Blueprint Extraction)

### 1.1 核心控制观念公式 (McKee Controlling Idea)
* **麦基控制观念一句话公式**：
  > “{ci['statement']}”
* **核心对抗价值对 (Core Dialectical Value Pair)**：`{ci['coreValue']}`
* **决胜驱动因果机制 (Decisive Driving Cause Mechanism)**：{ci['causeMechanism']}

### 1.2 标准二元对抗母题字典 (Canonical Dialectical Theme Registry)
| 母题ID (`theme_id`) | 母题名称 | 正题立场 (`Thesis`) | 反题立场 (`Antithesis`) | 标定色彩 (`HEX`) |
| :--- | :--- | :--- | :--- | :--- |
"""
    for th in dossier["dialecticalThemes"]:
        p_minus_1 += f"| `{th['id']}` | **{th['name']}** | {th['thesis']} | {th['antithesis']} | `{th['color']}` |\n"

    p_minus_1 += f"""
### 1.3 全书 500 字终极梗概 (Summary LOD 1 · 宏观鸟瞰)
> {dossier['masterSynopsis']}

---
"""

    # Replace title line and header
    if old_content.startswith("# 《《三体》全三部"):
        parts = old_content.split("## 0. 叙事轨道设定 (Tracks)", 1)
        if len(parts) == 2:
            body = "## 0. 叙事轨道设定 (Tracks)" + parts[1]
        else:
            body = old_content
    else:
        body = old_content

    # Now create Section 3 for Chapters
    sec_3 = """

---

## 3. 分章流光叙事账本与伏笔矩阵 (Narrative Chapters & Causal Hooks Registry - SOP V3.1)

| 章节ID | 卷/幕归属 | 序号 | 章节标题 | 时空锚标 (`Chronotope`) | 麦基极性跃迁 | 激活母题 | 挂载节点ID |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
"""
    for ch in chapters:
        chrono = ch["chronotopes"][0] if ch.get("chronotopes") else {}
        ch_str = f"{chrono.get('timeSpan', '')} · {chrono.get('spatialAnchor', '')}"
        sec_3 += f"| `{ch['id']}` | {ch.get('volumeOrAct', '')} | 第{ch['chapterIndex']}章 | **{ch['title']}** | {ch_str} | `{ch['valueChargeShift']}` | `{','.join(ch['activeThemes'])}` | `{','.join(ch['nodeIds'])}` |\n"

    sec_3 += "\n### 逐章高密微缩叙事散文与跨章伏笔契约 (Summary LOD 3)\n\n"

    for ch in chapters:
        sec_3 += f"#### 【{ch['id']}】第{ch['chapterIndex']}章：{ch['title']} ({ch.get('volumeOrAct', '')})\n"
        sec_3 += f"* **价值负荷跃迁**：`{ch['valueChargeShift']}`\n"
        sec_3 += f"* **流光叙事微缩散文**：\n  > {ch['proseStory']}\n"
        if ch.get("keyQuote"):
            sec_3 += f"* **原著标志性金句**：{ch['keyQuote']}\n"
        if ch.get("hooks"):
            sec_3 += "* **伏笔与契约 (Foreshadowing Hooks)**：\n"
            for hk in ch["hooks"]:
                htype = "🌱 埋设伏笔 (Setup)" if hk["type"] == "setup" else f"🎯 呼应伏笔 (Payoff ➔ `{hk.get('relatedHookId', '')}`)"
                sec_3 += f"  - `{hk['hookId']}` [{htype}]：{hk['description']}\n"
        sec_3 += "\n"

    new_full_content = p_minus_1 + body + sec_3

    with open(ledger_path, "w", encoding="utf-8") as f:
        f.write(new_full_content)

    print(f"Updated {ledger_path} with complete SOP V3.1 Macro Blueprint & Chapters Registry!")

if __name__ == "__main__":
    update_plot_ledger()
