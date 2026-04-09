from pathlib import Path


def test_repo_layout_contains_expected_directories() -> None:
    repo_root = Path(__file__).resolve().parents[1]

    assert (repo_root / "audio_ordering").is_dir()
    assert (repo_root / "scripts").is_dir()
    assert (repo_root / "tests" / "audio_ordering").is_dir()
    assert (repo_root / "input").is_dir()
    assert (repo_root / "output").is_dir()


def test_repo_layout_contains_placeholder_files() -> None:
    repo_root = Path(__file__).resolve().parents[1]

    assert (repo_root / "audio_ordering" / ".gitkeep").is_file()
    assert (repo_root / "scripts" / ".gitkeep").is_file()
    assert (repo_root / "tests" / "audio_ordering" / ".gitkeep").is_file()
    assert (repo_root / "input" / ".gitkeep").is_file()
    assert (repo_root / "output" / ".gitkeep").is_file()
