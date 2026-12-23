# visualize-story

一个面向 AI Agent 的叙事可视化 Skill（SOP V3.1），用于将长篇小说、电影与剧集拆解并构建为**零依赖、离线可用的单文件 HTML 交互图谱**：涵盖多轨时间轴、章节伴读梗概、全书深度解读智库与人物关系谱系图。

> 仓库根目录同时收录了可安装的 Skill 目录（`visualize-story/`）、5 部内置示例作品（`storylines/`）以及设计规范文档（`docs/`）。

---

## 核心特性

* **零依赖单文件离线交付**：生成脚本仅依赖 **Python 3.9+ 标准库**，无需安装任何第三方包；Tailwind CSS 已离线内联，产出的 `.html` 直接用浏览器双击即可完整交互。
* **四大叙事拓扑模型**：
  * `dual-helix`（双螺旋交互，1–2 轨）：如内外双线、价值转折对照
  * `orthogonal`（正交主副线，3–5 轨）：宏微观交织与家族宿命
  * `layered-spacetime`（多层时空交错，3–6 轨）：跨年代悬念与时间线叠合
  * `git-polyphony`（复调群像分流，5–15 轨）：多方博弈与支线生灭（分流 / 合流 / 终局）
* **叙事阅读与深度智库**：支持客观事件序 / 叙事顺序切换、章节伴读与防剧透进度控制、全书宏观主题与人物弧光解读，以及 `storylines/index.html` 作品总览页。
* **人物关系谱系子系统**：支持 `kinship`（亲族世代谱系）与 `network`（群像关系网络）双模式，提供从事实账本导入、离线排版编译、校验到独立 HTML 工作台构建的完整流水线。
* **四套动态背景预设**：内置 `cosmic`、`noir`、`redemption`、`legend` 四套主题氛围（定义于 `visualize-story/scripts/background_presets.py`），可按作品配置或在构建时临时覆盖。
* **移动端适配与排版底线**：内置移动端抽屉与响应式样式，构建阶段强制执行最小 `12px` 字号红线校验。

---

## 示例作品

克隆本仓库后，直接用浏览器打开 [storylines/index.html](storylines/index.html) 即可浏览全部示例：

| 作品 | 拓扑类型 | 节点 / 章节 | 关系图谱模式 | 故事线页面 | 关系图谱 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 《百年孤独》 | 正交主副线（`orthogonal`） | 28 / 20 | `kinship` | [查看](storylines/hundred_years/hundred_years_storyline.html) | [查看](storylines/hundred_years/hundred_years_genealogy.html) |
| 《三体》全三部 | 复调群像分流（`git-polyphony`） | 51 / 16 | `network` | [查看](storylines/three_body/three_body_storyline.html) | [查看](storylines/three_body/three_body_genealogy.html) |
| 《权力的游戏》 | 复调群像分流（`git-polyphony`） | 40 / 40 | `network` | [查看](storylines/game_of_thrones/game_of_thrones_storyline.html) | [查看](storylines/game_of_thrones/game_of_thrones_genealogy.html) |
| 《肖申克的救赎》 | 双螺旋交互（`dual-helix`） | 18 / 8 | `network` | [查看](storylines/shawshank/shawshank_storyline.html) | [查看](storylines/shawshank/shawshank_genealogy.html) |
| 《漫长的季节》 | 多层时空交错（`layered-spacetime`） | 26 / 待补齐\* | `network` | [查看](storylines/long_season/long_season_storyline.html) | [查看](storylines/long_season/long_season_genealogy.html) |

> \* 注：《漫长的季节》示例数据暂未补齐 `chapters` 与 `bookDossier`，当前未通过 `validate --strict` 校验，其余 4 部作品均已通过。

---

## 安装指南

由于可安装的 Skill 位于本仓库的 **`visualize-story/` 子目录**下，请仅将该子目录复制到你的 Agent Skills 目录中（不要直接把整个仓库根目录作为 Skill 安装）。

### 方式一：复制指令，让 AI Agent 自动安装（推荐）

#### A. 安装到当前项目（项目级 Skill）

复制以下内容发送给你的 Agent（如 Antigravity、Claude Code、Codex 等）：

```text
请帮我把 visualize-story 这个 skill 安装到当前项目的 skills 目录中：
1. 仓库地址：https://github.com/max-doo/visualize-story.git
2. 目标位置：如果当前项目已有 .agent/skills/、.agents/skills/、.claude/skills/ 或 .codex/skills/，请安装到对应目录下的 visualize-story/；如果没有，默认创建并使用 .agent/skills/visualize-story/（如果是 Claude Code 或 Codex 环境，请优先放到对应的 .claude/skills/visualize-story/ 或 .codex/skills/visualize-story/）。
3. 将仓库浅克隆（--depth 1）到临时目录，只把其中的 visualize-story/ 子目录内容复制到目标位置（若目标目录已存在则先清空或替换，避免嵌套子目录），随后删除临时克隆目录。
4. 确认目标目录下存在 SKILL.md、assets/、references/ 和 scripts/，并运行 `python <目标目录>/scripts/storyline_cli.py --help` 验证脚本可用（需 Python 3.9+）。
```

#### B. 安装到全局（所有项目通用）

复制以下内容发送给你的 Agent：

```text
请帮我把 visualize-story 这个 skill 安装到本机的全局 skills 目录中：
1. 仓库地址：https://github.com/max-doo/visualize-story.git
2. 根据你当前运行的 Agent 环境选择全局目录：
   - Antigravity: ~/.gemini/config/skills/visualize-story
   - Claude Code: ~/.claude/skills/visualize-story
   - Codex: ~/.codex/skills/visualize-story
3. 将仓库浅克隆（--depth 1）到临时目录，只把其中的 visualize-story/ 子目录内容复制到目标位置（若目标目录已存在则先清空或替换，避免嵌套子目录），随后删除临时克隆目录。
4. 确认目标目录下存在 SKILL.md、assets/、references/ 和 scripts/，并运行 `python <目标目录>/scripts/storyline_cli.py --help` 验证脚本可用（需 Python 3.9+）。
```

---

### 方式二：手动命令行安装

#### 1. 安装到当前项目

**macOS / Linux（以 `.agent/skills` 为例，Claude Code 可改为 `.claude/skills`，Codex 可改为 `.codex/skills`）：**

```bash
mkdir -p .agent/skills
git clone --depth 1 https://github.com/max-doo/visualize-story.git /tmp/visualize-story-repo
cp -r /tmp/visualize-story-repo/visualize-story .agent/skills/visualize-story
rm -rf /tmp/visualize-story-repo
```

**Windows PowerShell：**

```powershell
New-Item -ItemType Directory -Force -Path ".agent\skills" | Out-Null
$tmp = Join-Path $env:TEMP "visualize-story-repo"
if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
git clone --depth 1 https://github.com/max-doo/visualize-story.git $tmp
Copy-Item -Recurse -Force (Join-Path $tmp "visualize-story") ".agent\skills\visualize-story"
Remove-Item -Recurse -Force $tmp
```

#### 2. 安装到全局目录（以 Antigravity 为例）

**macOS / Linux：**

```bash
mkdir -p ~/.gemini/config/skills
git clone --depth 1 https://github.com/max-doo/visualize-story.git /tmp/visualize-story-repo
cp -r /tmp/visualize-story-repo/visualize-story ~/.gemini/config/skills/visualize-story
rm -rf /tmp/visualize-story-repo
```

**Windows PowerShell：**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\skills" | Out-Null
$tmp = Join-Path $env:TEMP "visualize-story-repo"
if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
git clone --depth 1 https://github.com/max-doo/visualize-story.git $tmp
Copy-Item -Recurse -Force (Join-Path $tmp "visualize-story") "$HOME\.gemini\config\skills\visualize-story"
Remove-Item -Recurse -Force $tmp
```

> 如使用其他工具，将目标路径替换为对应全局目录即可：
> * Claude Code：`~/.claude/skills/visualize-story`
> * Codex：`~/.codex/skills/visualize-story`

*(安装完成后，重新打开会话即可通过 `/visualize-story` 或自然语言触发该 Skill。)*

#### 3. 完整克隆（用于浏览示例与参与开发）

```bash
git clone https://github.com/max-doo/visualize-story.git
```

---

## 环境要求

* **Python 3.9+**（仅使用标准库，`pip` 零依赖）
* **Git**（用于克隆安装）
* 现代浏览器（Chrome / Edge / Safari / Firefox），用于打开生成的单文件 HTML

---

## 使用方法

### 在 Agent 对话中使用

* **显式调用**：
  ```text
  /visualize-story 帮我把《沙丘》第一部拆解成可交互的多轨故事线网页，并附上人物关系图谱
  ```
* **自然语言自动触发**：
  * “帮我梳理这部小说的时间线和多线叙事，生成可交互的故事线 HTML”
  * “把这部电影做成双螺旋故事线，带章节伴读和防剧透进度”
  * “给已有作品补一套人物关系谱系图”

### 配套 CLI 独立调用（可选）

在你的项目根目录执行，将 `<skill-dir>` 替换为实际的 `visualize-story` 安装目录（如 `.agent/skills/visualize-story`）：

```bash
# 1. 初始化项目
python <skill-dir>/scripts/storyline_cli.py init --title "作品名" --topology orthogonal --id my_story --out-dir storylines/my_story

# 2. 从事实账本导入为 JSON
python <skill-dir>/scripts/storyline_cli.py import-ledger --ledger storylines/my_story/plot_ledger.md --out storylines/my_story/story_data.json

# 3. 补充章节伴读与全书智库
python <skill-dir>/scripts/storyline_cli.py add-chapter --data storylines/my_story/story_data.json --id ch_01 --index 1 --title "第一章" --prose "200~350 字微缩因果散文" --value-shift "+ ➔ -" --nodes n1
python <skill-dir>/scripts/storyline_cli.py set-dossier --data storylines/my_story/story_data.json --from-json storylines/my_story/dossier.json

# 4. 严格校验并构建单文件 HTML（默认同步更新 storylines/index.html）
python <skill-dir>/scripts/storyline_cli.py validate --strict --data storylines/my_story/story_data.json
python <skill-dir>/scripts/storyline_cli.py build --strict --data storylines/my_story/story_data.json
```

更多增量命令（`add-track`、`add-era`、`add-character`、`add-node`、`dashboard`）与人物关系谱系子命令（`genealogy-init`、`genealogy-import`、`genealogy-compile`、`genealogy-validate`、`genealogy-build`），可通过以下命令查看完整参数：

```bash
python <skill-dir>/scripts/storyline_cli.py --help
```

### 背景预设

可在 `story_data.json` 中配置 `background.preset`，或在 `init` / `build` 时通过 `--background <preset>` 指定：

| 预设键 | 名称 | 氛围描述 |
| :--- | :--- | :--- |
| `cosmic`（默认） | 深空冷峻 | 冷黑深空、冰蓝流体星云与升腾量子星尘 |
| `noir` | 工业碎雪 | 钢青暮色、铁轨暗金余辉与升腾碎雪烟尘 |
| `redemption` | 破晓雨汽 | 风暴暗蓝、破晓蔚蓝与逆流升腾雨汽 |
| `legend` | 残阳烽烟 | 深赤残阳、青铜熔金与盘旋升空古战尘埃 |

---

## 目录结构

```text
visualize-story/
├── LICENSE                         # MIT 开源许可证
├── README.md                       # 项目说明与安装指南
├── visualize-story/                # 可安装的 Skill 本体目录
│   ├── SKILL.md                    # Skill 指令与 SOP V3.1 入口
│   ├── assets/                     # 单文件 HTML 模板、离线 Tailwind CSS 与示例 JSON
│   ├── references/                 # SOP、Schema、拓扑指南、提示词与谱系规范
│   └── scripts/                    # CLI、导入、校验、编译与构建脚本（纯标准库）
├── storylines/                     # 5 部示例作品的数据、产物与总览页 index.html
├── docs/                           # 架构设计、谱系管线与审计规范文档
└── scripts/                        # 仓库维护与辅助验证脚本
```

---

## 开源许可

本项目基于 [MIT License](LICENSE) 开源。
