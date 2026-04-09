from pathlib import Path
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)

from audio_ordering.app import run_ordering
from audio_ordering.models import TranscribedClip


class FakeTranscriber:
    def transcribe_directory(self, audio_dir: Path) -> list[TranscribedClip]:
        return [
            TranscribedClip(audio_dir / "clip-b.wav", "我直接给你一条比较清晰的路线", "zh"),
            TranscribedClip(audio_dir / "clip-a.wav", "大家好我是程序员小猴", "zh"),
        ]


def write_wav_stub(path: Path) -> None:
    path.write_bytes(b"RIFF\x00\x00\x00\x00WAVE")


def test_cli_help_runs_from_standalone_repo() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/order_audio_by_script.py", "--help"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0
    assert "Order short audio clips against a script file." in result.stdout


def test_run_ordering_smoke_writes_preview_and_sorted_audio(tmp_path: Path) -> None:
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()
    write_wav_stub(audio_dir / "clip-a.wav")
    write_wav_stub(audio_dir / "clip-b.wav")

    script_path = tmp_path / "script.md"
    script_path.write_text(
        "# 标题\n大家好，我是程序员小猴，\n我直接给你一条比较清晰的路线：\n",
        encoding="utf-8",
    )

    output_dir = tmp_path / "output"
    artifacts = run_ordering(
        audio_dir=audio_dir,
        script_path=script_path,
        output_dir=output_dir,
        execute=True,
        transcriber=FakeTranscriber(),
    )

    assert artifacts.preview_csv.exists()
    assert artifacts.preview_markdown.exists()
    assert artifacts.sorted_audio_dir.exists()
    assert sorted(path.name for path in artifacts.sorted_audio_dir.glob("*.wav")) == [
        "001_大家好我是程序员小猴.wav",
        "002_我直接给你一条比较清晰的路线.wav",
    ]
    assert sorted(path.name for path in audio_dir.glob("*.wav")) == ["clip-a.wav", "clip-b.wav"]
