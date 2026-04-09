from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
root_str = str(ROOT)
if root_str not in sys.path:
    sys.path.insert(0, root_str)

from audio_ordering.transcriber import FasterWhisperTranscriber


class RecordingTranscriber(FasterWhisperTranscriber):
    def __init__(self) -> None:
        pass

    def transcribe_file(self, audio_path: Path):  # type: ignore[override]
        return audio_path.name


def test_transcribe_directory_includes_common_audio_extensions(tmp_path: Path) -> None:
    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()
    for name in ["clip-a.wav", "clip-b.mp3", "clip-c.m4a", "clip-d.flac", "clip-e.aac", "clip-f.ogg", "ignore.txt"]:
        (audio_dir / name).write_bytes(b"data")

    transcriber = RecordingTranscriber()

    assert transcriber.transcribe_directory(audio_dir) == [
        "clip-a.wav",
        "clip-b.mp3",
        "clip-c.m4a",
        "clip-d.flac",
        "clip-e.aac",
        "clip-f.ogg",
    ]
