# Architecture

**Public name:** Course Revision Skill Pack（课程复习 Skill 合集）— for final-exam prep and day-to-day lecture study.  
**Repo path (install):** `wvov7/course-revision-skills`

This repository is an **Agent Skill pack**, not an application runtime. Coding agents (Cursor, Codex, Claude Code, and others supported by [`npx skills`](https://github.com/vercel-labs/skills)) load `SKILL.md` instructions on demand and may call optional local scripts/tools.

## Skill responsibilities

| Skill | Role | Default artifacts |
|-------|------|-------------------|
| `note-single-lecture` | Single-lecture study notes via mind map → prompt → notes | `note-single-lecture-work/<stem>/…`, `note-single-lecture/<stem>_课程笔记.md` |
| `open-book-layered-index` | Open-book retrieval index (topics → PDF/pages) | `revision_exam.md` |
| `closed-book-full-course-highlights` | Full-course, page-ordered coverage list | `exam_lecture_stat.md` |
| `closed-book-exam-focus` | Weighted exam topics from past papers × slides | `exam_lecture_summary.md` |
| `closed-book-single-lecture-analysis` | Deep, logic-reordered analysis of one lecture | `<Course>_L<n>_analysis.md` |

Boundaries:

- Index skills do **not** replace explanatory notes.
- Full-course highlights stay in **slide order**; single-lecture analysis may **reorder** by logic.
- `note-single-lecture` owns the mind-map + classroom-note pipeline; closed-book analysis owns exam-oriented deep prose.

Only `note-single-lecture` is intended for automatic discovery. Extension skills set `disable-model-invocation: true` and must be named explicitly.

## Recommended pipelines

```text
Closed-book:
  full-course-highlights → exam-focus → note-single-lecture
                                      ↘ single-lecture-analysis

Open-book:
  layered-index → (optional) note-single-lecture for understanding
```

## Artifact layout (`note-single-lecture`)

```text
workspace/
├── <Lecture>.pdf                          # user source
├── note-single-lecture-work/<stem>/       # intermediates (text, page images, outline.json, mind map, prompt)
└── note-single-lecture/<stem>_课程笔记.md  # final notes only
```

Mind-map PNG rendering is implemented by:

`skills/note-single-lecture/scripts/render_mindmap.py`

PDF text/page extraction relies on system poppler (`pdftotext`, `pdftoppm`) when available.

## Distribution

1. Push to GitHub (`wvov7/course-revision-skills`)
2. Users install with `npx skills add wvov7/course-revision-skills …`
3. Versioning via `VERSION` + `CHANGELOG.md` + git tags (`vX.Y.Z`)
4. Discoverability: [skills.sh](https://skills.sh) / Agent Skills ecosystem telemetry from installs

Suggested GitHub topics: `agent-skills`, `cursor`, `codex`, `claude-code`, `study-notes`, `exam-prep`, `education`.

## Quality gates

| Check | Command |
|-------|---------|
| Frontmatter / pack structure | `python scripts/validate_skills.py` |
| Script unit tests | `pytest` |
| Lint | `ruff check` / `ruff format --check` |
| CI | `.github/workflows/ci.yml` |

There is no LLM end-to-end CI: skill quality is enforced through contracts, samples under `references/`, and human review.
