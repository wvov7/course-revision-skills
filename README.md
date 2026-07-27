# 课件复习 Skill 合集

把本地 Agent（**Cursor / Codex / Claude Code**）变成英方课（及其他课件 PDF/PPT）复习助手：单讲笔记、开卷索引、闭卷考点与全课要点。

安装后，在课件目录里对 Agent 说「用某个 skill …」即可。

## Skill 选型

| 场景 | Skill | 默认产出 |
|------|-------|----------|
| 单讲中文笔记（思维导图 → 提示词 → 笔记） | `note-single-lecture` | `note-single-lecture/<stem>_课程笔记.md` |
| 开卷：Topic → 课件文件名/页码索引 | `open-book-layered-index` | `revision_exam.md` |
| 闭卷：历年题 × 课件 → 考点权重 | `closed-book-exam-focus` | `exam_lecture_summary.md` |
| 闭卷：全部课件逐页要点 | `closed-book-full-course-highlights` | `exam_lecture_stat.md` |
| 闭卷：单讲深入分析 | `closed-book-single-lecture-analysis` | `<Course>_L<n>_analysis.md` |

扩展 skill（除 `note-single-lecture` 外）默认**不会自动触发**，调用时请写全 skill 名。

## 一键安装（推荐）

需本机已安装 [Node.js](https://nodejs.org/)（用于 `npx`）：

```bash
npx skills add wvov7/note-single-lecture-skill -g -a cursor -a claude-code -a codex -y
```

只装某一个：

```bash
npx skills add wvov7/note-single-lecture-skill -g -a cursor --skill note-single-lecture -y
```

先查看仓库里有哪些 skill（应列出 **5** 个）：

```bash
npx skills add wvov7/note-single-lecture-skill --list
```

更新到最新版：再跑一遍上面的 `npx skills add ...` 即可。

说明：`npx skills add -a cursor` 会把 skill 装到 `~/.agents/skills/`（并登记给 Cursor）。若 Cursor Agent 里仍看不到，再用下面的手动方式复制到 `~/.cursor/skills/`。

## 备用：手动安装

先克隆仓库，再把 `skills/*` 复制到各 Agent 的用户 skills 目录。

```bash
git clone https://github.com/wvov7/note-single-lecture-skill.git
cd note-single-lecture-skill
```

**PowerShell（Windows）**

```powershell
$src = Join-Path (Get-Location) "skills"
foreach ($agent in @(".cursor", ".codex", ".claude", ".agents")) {
  $dest = Join-Path $env:USERPROFILE "$agent\skills"
  New-Item -ItemType Directory -Force -Path $dest | Out-Null
  Copy-Item -Recurse -Force "$src\*" $dest
}
```

**bash（macOS / Linux）**

```bash
SRC="$(pwd)/skills"
for agent in .cursor .codex .claude .agents; do
  mkdir -p "$HOME/$agent/skills"
  cp -R "$SRC"/* "$HOME/$agent/skills/"
done
```

落盘路径（全局）：

| 方式 / Agent | 路径 |
|--------------|------|
| `npx … -a cursor` | `~/.agents/skills/<skill-name>/` |
| Cursor 手动 / 经典个人目录 | `~/.cursor/skills/<skill-name>/` |
| Codex | `~/.codex/skills/` 或 `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/<skill-name>/` |

## 依赖（仅 `note-single-lecture` 需要）

思维导图渲染依赖 Python 与 PDF 工具：

```bash
pip install -r requirements.txt
```

| 依赖 | 用途 | 安装提示 |
|------|------|----------|
| Python 3 | 跑 `scripts/render_mindmap.py` | 系统包或官网安装 |
| Pillow | 渲染思维导图 PNG | 见上 `pip install` |
| `pdftotext` / `pdftoppm` | 抽文本、渲页面图 | **Windows**：[poppler](https://github.com/oschwartz10612/poppler-windows/releases) 并加入 PATH；**macOS**：`brew install poppler`；**Linux**：`sudo apt install poppler-utils` |

脚本位置（安装后）：`<skill-dir>/scripts/render_mindmap.py`。

## 怎么调用

在**包含课件**的工作目录里对 Agent 说：

```text
用 note-single-lecture 处理 Lecture 5. AI-Led Development.pdf，先生成思维导图，再生成笔记提示词和课程笔记。
```

```text
用 closed-book-full-course-highlights，把本目录全部课件做成逐页要点汇总。
```

```text
用 closed-book-exam-focus，结合 @oldResource 历年题和课件，输出考点权重与复习优先级。
```

```text
用 closed-book-single-lecture-analysis 深入分析 Lecture 3。
```

```text
用 open-book-layered-index，为开卷考试做 Topic → PDF 页码分层索引。
```

目录里有多个 PDF/PPT 时，**必须指定文件名**，避免选错课件。

## 推荐复习流水线

**闭卷**

1. `closed-book-full-course-highlights` — 建立全课覆盖清单  
2. `closed-book-exam-focus` — 按历年题排优先级  
3. `note-single-lecture` 或 `closed-book-single-lecture-analysis` — 对高权重单讲深挖  

**开卷**

1. `open-book-layered-index` — 做可检索索引  
2. 需要理解时再用 `note-single-lecture` 补笔记  

生成笔记后，建议**笔记与原课件双开**对照：先看笔记框架，再回课件核对图示、英文术语和原文答案。

## 输出目录（`note-single-lecture`）

源文件示例：`Lecture 5. AI-Led Development.pdf`

| 类型 | 路径 |
|------|------|
| 中间产物 | `note-single-lecture-work/Lecture 5. AI-Led Development/`（抽取文本、页图、`outline.json`、思维导图、提示词等） |
| 终稿笔记 | `note-single-lecture/Lecture 5. AI-Led Development_课程笔记.md` |

## 仓库结构

```text
.
├── README.md
├── LICENSE
├── requirements.txt
└── skills/
    ├── note-single-lecture/
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── scripts/render_mindmap.py
    │   └── references/lecture4-example.md
    ├── open-book-layered-index/
    ├── closed-book-exam-focus/
    ├── closed-book-full-course-highlights/
    └── closed-book-single-lecture-analysis/
```

## 故障排查

| 现象 | 处理 |
|------|------|
| `git` / `npx` 连不上 GitHub | 检查系统/代理；本仓库部分环境配置了 `http://127.0.0.1:7890`，代理未开时会失败 |
| 思维导图报错缺 Pillow | `pip install -r requirements.txt` |
| 找不到 `pdftotext` / `pdftoppm` | 安装 poppler 并确认在 PATH 中 |
| Agent 说没有该 skill | 确认已安装到对应 Agent 的 `skills` 目录；重启 Agent / 新开对话后再试 |
| 扩展 skill 从不自动出现 | 正常：需在提示里写全名，例如「用 closed-book-exam-focus …」 |
| 多课件选错文件 | 提示里写清完整文件名 |

## 贡献者

| 贡献 | 作者 | 工具 |
|------|------|------|
| `note-single-lecture` 及脚本 | wvov7 | Codex |
| 开卷 / 闭卷扩展 workflow | JohanHuang2005 | Cursor Composer 2.5 |

## License

MIT
