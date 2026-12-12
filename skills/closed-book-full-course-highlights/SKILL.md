---
name: closed-book-full-course-highlights
description: >-
  Produce page-ordered highlight summaries for all lecture PDFs in a course,
  marking multi-page topics as high-priority. Use for closed-book full-course
  review, 全课要点, exam_lecture_stat, complete slide coverage reports,
  or closed-book-full-course-highlights.
metadata:
  author: JohanHuang2005
  tool: Cursor Composer 2.5
---

# Closed-Book Full-Course Highlights

闭卷考试全课要点汇总。按课件原始顺序逐讲、逐页提取知识点，标注重复出现的高优先级主题。

## Applicability

- 闭卷复习第一阶段：建立全课知识覆盖清单
- 需对 `@lectureSlides` 全部 PDF 逐页处理
- 可与 `closed-book-exam-focus` 联用：本 skill 提供 Part 1 概括，后者提供考点权重

## Output Contract

默认输出 `exam_lecture_stat.md`（Part 1 部分）或独立文件：

```markdown
# <Course> Full-Course Highlights

## Course Structure & Module Connections（若课程分单元/大模块）
- 模块划分（Unit / Block → 对应讲次与核心主题）
- 模块间依赖与串联关系（如：工程直觉 → 应用场景 → 底层数学 → 渲染闭环）
- 课程编排顺序背后的教学逻辑

## Lecture N: <title>
**Learning objectives**: …
**Topics by page range**:
1. P1–P3: … [priority marker]
2. P4–P8: …

Priority marker: repeated across multiple pages within or across lectures.
```

优先级标记规则：同一概念在多页出现须标注为高优先级；单页单次出现可简写但不得删除。

## Workflow

### 1. Slide extraction

- 逐页读取全部 PDF/PPT
- 图文并重：表格、示意图、截图须文字化
- 记录 `(lecture_file, page)` 供后续考点映射引用
- 扫描件或稀疏文本页须 OCR 或渲染后识别

### 2. Per-lecture summarization

- 按 PDF 文件名 / 讲次原始顺序组织
- 不按逻辑重排（逻辑重排见 `single-lecture-analysis`）
- 每讲包含：学习目标、按页码区间的要点列表

### 3. Priority annotation

- 统计各概念在课件中的出现页数
- 跨页重复：标注高优先级
- 单页单次：简要记录，保留完整性

### 3.5 Module & Unit Synthesis（分单元/大模块课程）

若课程包含明显的单元（Unit）或大模块划分：

- 在逐讲要点之前增加 `## Course Structure & Module Connections` 概览区块
- 提炼每个模块的核心主题与学习目标
- 分析模块之间的前后依赖、理论与实践映射关系，以及课程按此顺序编排的原因，帮助学习者先建立全局认知再进入逐页细节

### 4. Large-course execution

课件数量较大时：

1. 批量提取至 `_extracted/`（JSON 或 Markdown，含页码元数据）
2. 分批生成各讲 summary
3. 合并为单一报告

## Constraints

- 不得跳过任何页面
- 不得省略边缘知识点
- 页码区间须连续、无重叠遗漏
- 与 `single-lecture-analysis` 区分：本 skill 覆盖全课、按原序；后者深入单讲、按逻辑重组

## Examples

```text
使用 closed-book-full-course-highlights：@lectureSlides 逐页概括全部课件要点，多页出现的概念标注高优先级，输出 exam_lecture_stat.md。
```

Short anonymized sample: `references/sample-output.md`.

## Attribution

- Author: JohanHuang2005
- Tool: Cursor Composer 2.5
