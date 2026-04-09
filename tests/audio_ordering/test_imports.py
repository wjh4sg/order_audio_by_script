def test_package_imports_work() -> None:
    from audio_ordering.app import run_ordering
    from audio_ordering.matcher import match_clips_to_script_order
    from audio_ordering.script_parser import build_script_segments, load_script_lines

    assert callable(run_ordering)
    assert callable(match_clips_to_script_order)
    assert callable(build_script_segments)
    assert callable(load_script_lines)
