from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)


def test_package_imports_work() -> None:
    from audio_ordering.app import run_ordering
    from audio_ordering.matcher import match_clips_to_script_order
    from audio_ordering.script_parser import build_script_segments, load_script_lines

    assert callable(run_ordering)
    assert callable(match_clips_to_script_order)
    assert callable(build_script_segments)
    assert callable(load_script_lines)
