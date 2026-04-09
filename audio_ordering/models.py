from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ScriptLine:
    line_number: int
    text: str
    normalized_text: str


@dataclass(frozen=True)
class ScriptSegment:
    start_index: int
    end_index: int
    start_line_number: int
    end_line_number: int
    text: str
    normalized_text: str


@dataclass(frozen=True)
class TranscribedClip:
    source_path: Path
    transcript_text: str
    language: str | None = None


@dataclass(frozen=True)
class MatchResult:
    order_index: int
    clip: TranscribedClip
    segment: ScriptSegment | None
    score: float
    low_confidence: bool


@dataclass(frozen=True)
class OrderingArtifacts:
    preview_csv: Path
    preview_markdown: Path
    sorted_audio_dir: Path
