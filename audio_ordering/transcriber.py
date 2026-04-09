from pathlib import Path

from faster_whisper import WhisperModel

from audio_ordering.models import TranscribedClip


class FasterWhisperTranscriber:
    def __init__(self, model_name: str = "small", language: str = "zh") -> None:
        self.language = language
        self.model = WhisperModel(model_name, device="auto", compute_type="int8")

    def transcribe_directory(self, audio_dir: Path) -> list[TranscribedClip]:
        audio_files = sorted(audio_dir.glob("*.wav"))
        return [self.transcribe_file(audio_path) for audio_path in audio_files]

    def transcribe_file(self, audio_path: Path) -> TranscribedClip:
        segments, info = self.model.transcribe(
            str(audio_path),
            language=self.language,
            beam_size=5,
            vad_filter=True,
        )
        transcript_text = "".join(segment.text.strip() for segment in segments).strip()
        return TranscribedClip(audio_path, transcript_text, info.language)
