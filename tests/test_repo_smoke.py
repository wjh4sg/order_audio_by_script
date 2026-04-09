from pathlib import Path
import subprocess
import sys


def test_cli_help_runs_from_standalone_repo() -> None:
    repo_root = Path(__file__).resolve().parents[1]

    result = subprocess.run(
        [sys.executable, "scripts/order_audio_by_script.py", "--help"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    assert "Order short audio clips against a script file." in result.stdout
