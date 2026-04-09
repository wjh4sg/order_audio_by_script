import csv
from pathlib import Path
import re
import shutil
from shutil import copy2

from audio_ordering.models import MatchResult, OrderingArtifacts

_ILLEGAL_FILENAME_RE = re.compile(r'[<>:"/\\|?*]+')
_FILENAME_PUNCTUATION_RE = re.compile(r"[\s\u3000\-—_,.!?，。！？：:；;“”\"'‘’、()（）\[\]{}<>《》]+")


def sanitize_filename_excerpt(text: str, max_length: int = 20) -> str:
    cleaned = _ILLEGAL_FILENAME_RE.sub("", text)
    cleaned = _FILENAME_PUNCTUATION_RE.sub("", cleaned).strip(" .")
    cleaned = cleaned[:max_length]
    return cleaned or "untitled"


def build_output_name(match: MatchResult) -> str:
    suffix = match.clip.source_path.suffix.lower() or ".wav"
    excerpt_source = match.segment.text.splitlines()[0] if match.segment else match.clip.transcript_text
    return f"{match.order_index:03d}_{sanitize_filename_excerpt(excerpt_source)}{suffix}"


def write_preview_files(matches: list[MatchResult], output_dir: Path) -> OrderingArtifacts:
    output_dir.mkdir(parents=True, exist_ok=True)
    preview_csv = output_dir / "ordering_preview.csv"
    preview_markdown = output_dir / "ordering_preview.md"

    with preview_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "order",
                "original_name",
                "suggested_name",
                "transcript_text",
                "matched_start_line",
                "matched_end_line",
                "score",
                "low_confidence",
                "matched_script",
            ]
        )
        for match in matches:
            writer.writerow(
                [
                    match.order_index,
                    match.clip.source_path.name,
                    build_output_name(match),
                    match.clip.transcript_text,
                    match.segment.start_line_number if match.segment else "",
                    match.segment.end_line_number if match.segment else "",
                    f"{match.score:.3f}",
                    str(match.low_confidence),
                    match.segment.text.replace("\n", " / ") if match.segment else "",
                ]
            )

    markdown_lines = [
        "| order | original_name | suggested_name | transcript_text | matched_start_line | score | low_confidence | matched_script |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for match in matches:
        matched_script = match.segment.text.replace("\n", " / ") if match.segment else ""
        markdown_lines.append(
            f"| {match.order_index} | {match.clip.source_path.name} | {build_output_name(match)} | {match.clip.transcript_text} | {match.segment.start_line_number if match.segment else ''} | {match.score:.3f} | {match.low_confidence} | {matched_script} |"
        )
    preview_markdown.write_text("\n".join(markdown_lines) + "\n", encoding="utf-8")

    return OrderingArtifacts(
        preview_csv=preview_csv,
        preview_markdown=preview_markdown,
        sorted_audio_dir=output_dir / "sorted_audio",
    )


def copy_sorted_audio(matches: list[MatchResult], target_dir: Path) -> None:
    if target_dir.exists():
        for child in target_dir.iterdir():
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    target_dir.mkdir(parents=True, exist_ok=True)
    for match in matches:
        copy2(match.clip.source_path, target_dir / build_output_name(match))
