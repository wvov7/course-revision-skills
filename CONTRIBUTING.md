# Contributing

Thanks for helping improve this Agent Skill pack. Contributions are welcome in Chinese or English.

Please read the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security Policy](SECURITY.md) before opening issues or pull requests.

## Ways to contribute

- Fix typos or clarify `SKILL.md` / README instructions
- Improve `render_mindmap.py` or add tests
- Add short, anonymized reference samples under `skills/*/references/`
- Propose a new skill (open an issue first with the skill proposal template)
- Improve CI, docs, or install troubleshooting

Do **not** commit copyrighted lecture PDFs, full exam papers, or personal course materials. Use short anonymized Markdown samples only.

## Development setup

```bash
git clone https://github.com/wvov7/course-revision-skills.git
cd course-revision-skills
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install "pytest>=8" "ruff>=0.9"
# optional metadata install (not required for CI):
# pip install -e ".[dev]"
```

### Local checks

```bash
# Skill pack structure + frontmatter
python scripts/validate_skills.py

# Mind-map renderer tests
pytest

# Lint / format (Python)
ruff check .
ruff format .
```

## Editing skills

Each skill lives in `skills/<skill-name>/` and must contain `SKILL.md` with YAML frontmatter:

| Field | Rules |
|-------|--------|
| `name` | Lowercase letters, numbers, hyphens; **must match** the directory name |
| `description` | Non-empty, max 1024 characters; third person; include WHAT and WHEN |
| `disable-model-invocation` | Required `true` for every skill except `note-single-lecture` |
| `metadata.author` | Recommended |

Minimum section skeleton (keep existing content; fill gaps if missing):

1. Applicability
2. Output Contract
3. Workflow
4. Examples (invocation and/or sample pointers)

If you change an **Output Contract** (default filenames, folder layout, or required artifacts):

1. Update the skill’s `SKILL.md`
2. Update the skill table in `README.md` / `README.en.md`
3. Add a `CHANGELOG.md` entry under `### Changed` or `### Breaking`

## Pull requests

1. Fork and create a branch from `main`
2. Make focused changes (one concern per PR when practical)
3. Run the local checks above
4. Fill in the PR template
5. Link related issues

Maintainers may ask for follow-ups on contract clarity, sample quality, or CI failures.

## Release process (maintainers)

Version is stored in [`VERSION`](VERSION) and should match `pyproject.toml` / `CHANGELOG.md`.

1. Update `CHANGELOG.md` (`## [X.Y.Z] - YYYY-MM-DD`)
2. Set `VERSION` and `pyproject.toml` version to `X.Y.Z`
3. Merge to `main`
4. Tag and push: `git tag vX.Y.Z && git push origin vX.Y.Z`
5. Create a [GitHub Release](https://github.com/wvov7/course-revision-skills/releases) from the tag

Users refresh installed skills with:

```bash
npx skills update
# or re-run
npx skills add wvov7/course-revision-skills -g -a cursor -a claude-code -a codex -y
```

## Repository settings (maintainers, GitHub UI)

Suggested GitHub repository configuration:

- **Description** (About): `Course Revision Skills — final-exam prep & daily study (notes, open-book index, closed-book exam focus)`
- **Topics**: `agent-skills`, `cursor`, `codex`, `claude-code`, `study-notes`, `exam-prep`, `education`
- Enable Issues
- Protect `main` (require PR + green CI when possible)

Discovery: installs via [`npx skills`](https://github.com/vercel-labs/skills) may appear on [skills.sh](https://skills.sh).

## Questions

Open a GitHub Discussion or Issue. For security-sensitive reports, see [SECURITY.md](SECURITY.md).
