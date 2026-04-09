from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)

from audio_ordering.models import ScriptLine
from audio_ordering.script_parser import build_script_segments
from audio_ordering.script_parser import load_script_lines, normalize_text


def test_load_script_lines_skips_headings_and_blank_lines(tmp_path: Path) -> None:
    script_path = tmp_path / "script.md"
    script_path.write_text(
        "# 标题\n\n大家好，我是程序员小猴，\n\n## 子标题\n这一期直接说一个很多人都纠结的问题，\n",
        encoding="utf-8",
    )

    lines = load_script_lines(script_path)

    assert [line.line_number for line in lines] == [3, 6]
    assert [line.text for line in lines] == [
        "大家好，我是程序员小猴，",
        "这一期直接说一个很多人都纠结的问题，",
    ]


def test_normalize_text_removes_punctuation_whitespace_and_case() -> None:
    assert normalize_text(" AI 工具，到底该怎么选？ Trae! ") == "ai工具到底该怎么选trae"


def test_build_script_segments_creates_one_to_three_line_windows() -> None:
    lines = [
        ScriptLine(2, "大家好，我是程序员小猴，", "大家好我是程序员小猴"),
        ScriptLine(3, "这一期直接说一个很多人都纠结的问题，", "这一期直接说一个很多人都纠结的问题"),
        ScriptLine(4, "AI 工具到底该怎么选。", "ai工具到底该怎么选"),
    ]

    segments = build_script_segments(lines, max_lines_per_segment=3)

    assert [(segment.start_line_number, segment.end_line_number, segment.normalized_text) for segment in segments] == [
        (2, 2, "大家好我是程序员小猴"),
        (2, 3, "大家好我是程序员小猴这一期直接说一个很多人都纠结的问题"),
        (2, 4, "大家好我是程序员小猴这一期直接说一个很多人都纠结的问题ai工具到底该怎么选"),
        (3, 3, "这一期直接说一个很多人都纠结的问题"),
        (3, 4, "这一期直接说一个很多人都纠结的问题ai工具到底该怎么选"),
        (4, 4, "ai工具到底该怎么选"),
    ]
