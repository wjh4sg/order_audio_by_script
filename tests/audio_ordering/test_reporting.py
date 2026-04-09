from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)

from audio_ordering.models import MatchResult, ScriptSegment, TranscribedClip
from audio_ordering.reporting import copy_sorted_audio


def write_wav_stub(path: Path) -> None:
    path.write_bytes(b"RIFF\x00\x00\x00\x00WAVE")


def test_copy_sorted_audio_replaces_stale_files(tmp_path: Path) -> None:
    source_dir = tmp_path / "source"
    source_dir.mkdir()
    first = source_dir / "clip-a.wav"
    second = source_dir / "clip-b.wav"
    write_wav_stub(first)
    write_wav_stub(second)

    target_dir = tmp_path / "sorted_audio"
    target_dir.mkdir()
    write_wav_stub(target_dir / "stale.wav")

    matches = [
        MatchResult(
            order_index=1,
            clip=TranscribedClip(first, "大家好我是程序员小猴", "zh"),
            segment=ScriptSegment(0, 0, 2, 2, "大家好，我是程序员小猴，", "大家好我是程序员小猴"),
            score=0.99,
            low_confidence=False,
        ),
        MatchResult(
            order_index=2,
            clip=TranscribedClip(second, "我直接给你一条比较清晰的路线", "zh"),
            segment=ScriptSegment(1, 1, 3, 3, "我直接给你一条比较清晰的路线：", "我直接给你一条比较清晰的路线"),
            score=0.98,
            low_confidence=False,
        ),
    ]

    copy_sorted_audio(matches, target_dir)

    assert sorted(path.name for path in target_dir.iterdir()) == [
        "001_大家好我是程序员小猴.wav",
        "002_我直接给你一条比较清晰的路线.wav",
    ]
