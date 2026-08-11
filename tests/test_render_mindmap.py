from __future__ import annotations

import json
from pathlib import Path

import pytest
from PIL import Image

import render_mindmap as rm

FIXTURE = {
    "title": "Sample Lecture",
    "children": [
        {
            "title": "Topic A",
            "children": [{"title": "Detail A1"}, {"title": "Detail A2"}],
        },
        {
            "title": "Topic B",
            "children": [{"title": "Detail B1"}],
        },
    ],
}


def test_parse_builds_tree() -> None:
    root = rm.parse(FIXTURE)
    assert root.title == "Sample Lecture"
    assert len(root.children) == 2
    assert root.children[0].title == "Topic A"
    assert len(root.children[0].children) == 2
    assert root.children[0].depth == 1


def test_parse_empty_title() -> None:
    root = rm.parse({"title": "  ", "children": []})
    assert root.title == ""
    assert root.children == []


def test_wrap_text_short() -> None:
    assert rm.wrap_text("hello", 20) == ["hello"]


def test_wrap_text_breaks_on_punctuation() -> None:
    text = "这是一段，需要在逗号处断开的较长标题内容"
    lines = rm.wrap_text(text, 8)
    assert len(lines) >= 2
    assert "".join(lines).replace(" ", "") == text.replace(" ", "")


def test_render_writes_png(tmp_path: Path) -> None:
    out = tmp_path / "mindmap.png"
    rm.render(FIXTURE, out)
    assert out.is_file()
    with Image.open(out) as img:
        assert img.format == "PNG"
        assert img.size[0] > 100
        assert img.size[1] > 100


def test_main_success(tmp_path: Path) -> None:
    outline = tmp_path / "outline.json"
    output = tmp_path / "out.png"
    outline.write_text(json.dumps(FIXTURE), encoding="utf-8")
    assert rm.main(["render_mindmap.py", str(outline), str(output)]) == 0
    assert output.is_file()


def test_main_usage_error() -> None:
    assert rm.main(["render_mindmap.py"]) == 2


def test_main_bad_json(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text("{not-json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        rm.main(["render_mindmap.py", str(bad), str(tmp_path / "x.png")])
