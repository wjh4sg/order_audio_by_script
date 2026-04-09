from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)

from audio_ordering.matcher import match_clips_to_script_order
from audio_ordering.models import ScriptLine, TranscribedClip
from audio_ordering.script_parser import build_script_segments


def test_match_clips_to_script_order_sorts_unordered_clips_by_script_position() -> None:
    lines = [
        ScriptLine(2, "大家好，我是程序员小猴，", "大家好我是程序员小猴"),
        ScriptLine(3, "这一期直接说一个很多人都纠结的问题，", "这一期直接说一个很多人都纠结的问题"),
        ScriptLine(4, "AI 工具到底该怎么选。", "ai工具到底该怎么选"),
    ]
    segments = build_script_segments(lines, max_lines_per_segment=2)
    clips = [
        TranscribedClip(Path("b.wav"), "这一期直接说一个很多人都纠结的问题", "zh"),
        TranscribedClip(Path("c.wav"), "ai工具到底该怎么选", "zh"),
        TranscribedClip(Path("a.wav"), "大家好我是程序员小猴", "zh"),
    ]

    matches = match_clips_to_script_order(clips, segments, confidence_threshold=0.55)

    assert [match.clip.source_path.name for match in matches] == ["a.wav", "b.wav", "c.wav"]
    assert [match.segment.start_line_number if match.segment else None for match in matches] == [2, 3, 4]


def test_match_clips_to_script_order_flags_collisions_as_low_confidence() -> None:
    lines = [
        ScriptLine(2, "大家好，我是程序员小猴，", "大家好我是程序员小猴"),
        ScriptLine(3, "这一期直接说一个很多人都纠结的问题，", "这一期直接说一个很多人都纠结的问题"),
    ]
    segments = build_script_segments(lines, max_lines_per_segment=2)
    clips = [
        TranscribedClip(Path("x.wav"), "大家好我是程序员小猴", "zh"),
        TranscribedClip(Path("y.wav"), "大家好我是程序员小猴", "zh"),
    ]

    matches = match_clips_to_script_order(clips, segments, confidence_threshold=0.70)

    assert matches[0].segment.start_line_number == 2
    assert matches[0].low_confidence is False
    assert matches[1].segment.start_line_number == 2
    assert matches[1].low_confidence is True
