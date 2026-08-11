# Security Policy

## Supported versions

**Course Revision Skills**（课程复习 Skill 合集）is an **Agent Skill pack** distributed via GitHub and `npx skills add` (repo path: `wvov7/course-revision-skills`). Security fixes apply to the latest `main` branch and the newest tagged release.

| Version | Supported |
|---------|-----------|
| latest `main` / newest tag | Yes |
| older tags | Best effort |

## What this pack does on your machine

Skills are Markdown instructions for coding agents. The pack also includes an optional Python script:

- `skills/note-single-lecture/scripts/render_mindmap.py` — reads a local JSON outline and writes a PNG mind map

Agents following these skills may also invoke system tools such as `pdftotext` / `pdftoppm` (poppler) to extract text and page images from lecture PDFs you provide.

**Before installing**, review:

1. Each `skills/*/SKILL.md`
2. Any files under `skills/*/scripts/`

Do not install skills you have not inspected, especially if your agent has broad filesystem or shell access.

## Reporting a vulnerability

Please do **not** open a public GitHub issue for security-sensitive reports.

Instead:

1. Open a [GitHub Security Advisory](https://github.com/wvov7/course-revision-skills/security/advisories/new) for this repository, **or**
2. Email the maintainers via the contact listed on the [GitHub profile](https://github.com/wvov7) of the primary maintainer

Include:

- Description of the issue and impact
- Steps to reproduce
- Affected skill name or script path
- Suggested fix if you have one

We aim to acknowledge reports within 7 days and to publish a fix or mitigation as soon as practical.

## Scope

In scope:

- Unsafe defaults in shipped scripts
- Instructions in `SKILL.md` that would clearly encourage destructive or credential-exfiltrating behavior
- Supply-chain issues in documented install commands for this repository

Out of scope:

- Misuse of a general-purpose coding agent outside this pack’s instructions
- Vulnerabilities in third-party tools (Node.js, Pillow, poppler, Cursor, Codex, Claude Code)
- Lecture PDFs or exam materials you process locally
