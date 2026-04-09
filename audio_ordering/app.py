from pathlib import Path

from audio_ordering.matcher import match_clips_to_script_order
from audio_ordering.models import OrderingArtifacts
from audio_ordering.reporting import copy_sorted_audio, write_preview_files
from audio_ordering.script_parser import build_script_segments, load_script_lines
from audio_ordering.transcriber import FasterWhisperTranscriber


def run_ordering(
    *,
    audio_dir: Path,
    script_path: Path,
    output_dir: Path,
    execute: bool,
    transcriber: object | None = None,
) -> OrderingArtifacts:
    script_lines = load_script_lines(script_path)
    script_segments = build_script_segments(script_lines, max_lines_per_segment=3)
    active_transcriber = transcriber or FasterWhisperTranscriber()
    clips = active_transcriber.transcribe_directory(audio_dir)
    matches = match_clips_to_script_order(clips, script_segments)
    artifacts = write_preview_files(matches, output_dir)
    if execute:
        copy_sorted_audio(matches, artifacts.sorted_audio_dir)
    return artifacts
