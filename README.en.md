# Course Revision Skill Pack

**课程复习 Skill 合集** — Agent skills for **final-exam prep** and **day-to-day study**

[中文 README](README.md)

Turn local agents (**Cursor / Codex / Claude Code**) into a reusable lecture-revision pipeline: follow lectures with single-lecture notes, then prepare open-book indexes or closed-book exam focus and full-course highlights. Works with English and other lecture PDFs/PPTs.

After install, in a folder that contains your slides, ask the agent to “use \<skill-name\> …”.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-5-blue.svg)](skills/)
[![CI](https://github.com/wvov7/course-revision-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/wvov7/course-revision-skills/actions/workflows/ci.yml)

## Why this pack instead of writing your own skill?

One-off “write me a revision skill” prompts usually lack stable output contracts, open/closed-book role split, and multi-course iteration. This pack is different because:

| Point | Detail |
|-------|--------|
| Real-world validation | Used and iterated by multiple people on **Queen Mary University of London** courses in the **BUPT–QMUL** (Beijing University of Posts and Telecommunications) joint programme—not a one-shot prompt draft |
| Outcome signal | Users’ related course averages were around **~90 / 100** (results still vary by background and exam format) |
| Full scenario coverage | Daily notes ↔ open-book index ↔ closed-book weights / full-course highlights / deep single-lecture analysis |
| Predictable contracts | Default paths and structures are fixed in each `SKILL.md` for review against slides and for community iteration |

Grades depend on many factors; the pack is a battle-tested workflow, not a score guarantee.

## Skill chooser

| Scenario | Skill | Default output |
|----------|-------|----------------|
| Single-lecture Chinese notes (mind map → prompt → notes) | `note-single-lecture` | `note-single-lecture/<stem>_课程笔记.md` |
| Open-book: Topic → PDF / page index | `open-book-layered-index` | `revision_exam.md` |
| Closed-book: past papers × slides → topic weights | `closed-book-exam-focus` | `exam_lecture_summary.md` |
| Closed-book: page-ordered highlights for all lectures | `closed-book-full-course-highlights` | `exam_lecture_stat.md` |
| Closed-book: deep analysis of one lecture | `closed-book-single-lecture-analysis` | `<Course>_L<n>_analysis.md` |

Extension skills (everything except `note-single-lecture`) do **not** auto-invoke; name the skill explicitly.

## Install (recommended)

Requires [Node.js](https://nodejs.org/) for `npx`:

```bash
npx skills add wvov7/course-revision-skills -g -a cursor -a claude-code -a codex -y
```

One skill only:

```bash
npx skills add wvov7/course-revision-skills -g -a cursor --skill note-single-lecture -y
```

List skills in the repo (should show **5**):

```bash
npx skills add wvov7/course-revision-skills --list
```

Update: re-run the install command, or `npx skills update`.

Part of the open [Agent Skills](https://github.com/vercel-labs/skills) ecosystem ([skills.sh](https://skills.sh)).

## Security note

Before installing, review each `SKILL.md` and any `scripts/` under `skills/`. Agents may read/write local files and call PDF tools you provide. See [SECURITY.md](SECURITY.md).

## Dependencies (`note-single-lecture` only)

```bash
pip install -r requirements.txt
```

| Dependency | Purpose | Install hint |
|------------|---------|--------------|
| Python 3.10+ | Run `scripts/render_mindmap.py` | System package or python.org |
| Pillow | Mind-map PNG | via `pip` above |
| `pdftotext` / `pdftoppm` | Text + page images | Windows: [poppler](https://github.com/oschwartz10612/poppler-windows/releases) on PATH; macOS: `brew install poppler`; Linux: `sudo apt install poppler-utils` |

## Manual install & usage

See the [Chinese README](README.md) for PowerShell/bash copy steps, invocation examples, revision pipelines, output paths, and troubleshooting.

Architecture overview: [docs/architecture.md](docs/architecture.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please follow the [Code of Conduct](CODE_OF_CONDUCT.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

MIT
