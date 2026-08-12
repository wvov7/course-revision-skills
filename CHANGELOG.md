# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Rename repository to **`course-revision-skills`** (Course Revision Skills / 课程复习 Skill 合集)
- Public about copy: final-exam prep and daily study; install path `wvov7/course-revision-skills`
- README: add “why this pack vs writing your own skill” (multi-user validation on QMUL / BUPT joint-programme courses; related course averages around ~90)
- Fix `pyproject.toml` UTF-8 BOM that broke CI `pip install -e` / pytest config parsing
- CI installs pytest/ruff directly (skill pack is not an installable app package)

## [0.1.0] - 2026-03-24

### Added

- Five agent skills for lecture revision: `note-single-lecture`, `open-book-layered-index`, `closed-book-exam-focus`, `closed-book-full-course-highlights`, `closed-book-single-lecture-analysis`
- Mind-map renderer script `skills/note-single-lecture/scripts/render_mindmap.py` (Pillow)
- Open-source community docs: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue/PR templates
- CI for skill frontmatter validation and `render_mindmap` unit tests
- Architecture overview in `docs/architecture.md`
- Short reference samples for extension skills

[Unreleased]: https://github.com/wvov7/course-revision-skills/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/wvov7/course-revision-skills/releases/tag/v0.1.0
