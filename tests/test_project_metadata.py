from pathlib import Path


def test_project_metadata_files_exist_and_explain_usage() -> None:
    repo_root = Path(__file__).resolve().parents[1]

    readme = (repo_root / "README.md").read_text(encoding="utf-8")
    requirements = (repo_root / "requirements.txt").read_text(encoding="utf-8")
    gitignore = (repo_root / ".gitignore").read_text(encoding="utf-8")
    input_readme = (repo_root / "input" / "README.md").read_text(encoding="utf-8")

    assert "音频识别并按文字稿排序" in readme
    assert "python scripts/order_audio_by_script.py" in readme
    assert "faster-whisper" in requirements
    assert "pytest" in requirements
    assert "output/*" in gitignore
    assert "!output/.gitkeep" in gitignore
    assert "input/audio/" in input_readme
    assert "input/script.md" in input_readme
