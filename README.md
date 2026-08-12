# 课程复习 Skill 合集

**Course Revision Skills** — 面向**期末备考**与**日常学习**的 Agent Skill 合集

[English README](README.en.md)

把本地 Agent（**Cursor / Codex / Claude Code**）变成可复用的课件复习流水线：日常跟课做单讲笔记，考前做开卷索引 / 闭卷考点与全课要点。适用于英方课及其他 PDF/PPT 课件。

安装后，在课件目录里对 Agent 说「用某个 skill …」即可。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-5-blue.svg)](skills/)
[![CI](https://github.com/wvov7/course-revision-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/wvov7/course-revision-skills/actions/workflows/ci.yml)

## 为什么用现成合集，而不是自己写 skill？

临时让 Agent「帮我写个复习 skill」往往缺稳定输出契约、缺开闭卷分工，也难以在多门课上反复打磨。本合集的差异在于：

| 点 | 说明 |
|----|------|
| 真实使用验证 | 在 **Queen Mary University of London（伦敦玛丽女王大学）** 相关课程中由多人使用并迭代；该培养路径为与**北京邮电大学**合作的中外合作办学项目，而非一次性提示词草稿 |
| 成绩侧反馈 | 使用者相关课程**均分约在 90 分左右**（个体差异与课程难度仍会影响结果） |
| 场景覆盖完整 | 日常单讲笔记 ↔ 开卷检索索引 ↔ 闭卷考点权重 / 全课要点 / 单讲深挖，可按流水线组合 |
| 契约可预期 | 默认产出路径与结构写死在 `SKILL.md`，便于对照课件复查，也便于社区继续改进 |

成绩受个人基础、出勤与考试形式影响；合集提供的是经过验证的复习工作流，而非分数保证。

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
npx skills add wvov7/course-revision-skills -g -a cursor -a claude-code -a codex -y
```

只装某一个：

```bash
npx skills add wvov7/course-revision-skills -g -a cursor --skill note-single-lecture -y
```

先查看仓库里有哪些 skill（应列出 **5**）：

```bash
npx skills add wvov7/course-revision-skills --list
```

更新到最新版：再跑一遍上面的 `npx skills add ...`，或使用 `npx skills update`。

说明：`npx skills add -a cursor` 会把 skill 装到 `~/.agents/skills/`（并登记给 Cursor）。若 Cursor Agent 里仍看不到，再用下面的手动方式复制到 `~/.cursor/skills/`。

本仓库属于开放 [Agent Skills](https://github.com/vercel-labs/skills) 生态，可在 [skills.sh](https://skills.sh) 发现同类 skill pack。

## 安全说明

安装前请审阅各 `SKILL.md` 以及 `skills/*/scripts/` 下的脚本。Agent 可能读写本地文件，并调用你提供的 PDF 工具。详见 [SECURITY.md](SECURITY.md)。

## 备用：手动安装

先克隆仓库，再把 `skills/*` 复制到各 Agent 的用户 skills 目录。

```bash
git clone https://github.com/wvov7/course-revision-skills.git
cd course-revision-skills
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
| Python 3.10+ | 跑 `scripts/render_mindmap.py` | 系统包或官网安装 |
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

架构与职责边界见 [docs/architecture.md](docs/architecture.md)。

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
├── README.en.md
├── LICENSE
├── VERSION
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── pyproject.toml
├── requirements.txt
├── docs/
│   └── architecture.md
├── scripts/
│   └── validate_skills.py
├── tests/
└── skills/
    ├── note-single-lecture/
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── scripts/render_mindmap.py
    │   └── references/lecture4-example.md
    ├── open-book-layered-index/
    │   ├── SKILL.md
    │   └── references/sample-output.md
    ├── closed-book-exam-focus/
    │   ├── SKILL.md
    │   └── references/sample-output.md
    ├── closed-book-full-course-highlights/
    │   ├── SKILL.md
    │   └── references/sample-output.md
    └── closed-book-single-lecture-analysis/
        ├── SKILL.md
        └── references/sample-output.md
```

## 故障排查

| 现象 | 处理 |
|------|------|
| `git` / `npx` 连不上 GitHub | 检查网络与系统/终端代理设置；确认能访问 `github.com` |
| 思维导图报错缺 Pillow | `pip install -r requirements.txt` |
| 找不到 `pdftotext` / `pdftoppm` | 安装 poppler 并确认在 PATH 中 |
| Agent 说没有该 skill | 确认已安装到对应 Agent 的 `skills` 目录；重启 Agent / 新开对话后再试 |
| 扩展 skill 从不自动出现 | 正常：需在提示里写全名，例如「用 closed-book-exam-focus …」 |
| 多课件选错文件 | 提示里写清完整文件名 |

## 贡献

欢迎提 Issue / PR。请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)，并遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。变更记录见 [CHANGELOG.md](CHANGELOG.md)。

贡献者可在 [GitHub Contributors](https://github.com/wvov7/course-revision-skills/graphs/contributors) 查看。

| 贡献 | 作者 | 工具 |
|------|------|------|
| `note-single-lecture` 及脚本 | wvov7 | Codex |
| 开卷 / 闭卷扩展 workflow | JohanHuang2005 | Cursor Composer 2.5 |

## License

MIT
