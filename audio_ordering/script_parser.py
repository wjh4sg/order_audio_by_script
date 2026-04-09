from pathlib import Path
import re

from audio_ordering.models import ScriptLine, ScriptSegment

_HEADING_RE = re.compile(r"^#+\s*")
_PUNCTUATION_RE = re.compile(r"[\s\u3000\-—_,.!?，。！？：:；;“”\"'‘’、()（）\[\]{}<>《》]+")


def normalize_text(text: str) -> str:
    lowered = text.strip().lower()
    return _PUNCTUATION_RE.sub("", lowered)


def load_script_lines(path: Path) -> list[ScriptLine]:
    script_lines: list[ScriptLine] = []
    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        text = raw_line.strip()
        if not text or _HEADING_RE.match(text):
            continue
        script_lines.append(
            ScriptLine(
                line_number=line_number,
                text=text,
                normalized_text=normalize_text(text),
            )
        )
    return script_lines


def build_script_segments(lines: list[ScriptLine], max_lines_per_segment: int = 3) -> list[ScriptSegment]:
    segments: list[ScriptSegment] = []
    for start_index in range(len(lines)):
        max_end = min(len(lines), start_index + max_lines_per_segment)
        for end_index in range(start_index, max_end):
            window = lines[start_index : end_index + 1]
            segments.append(
                ScriptSegment(
                    start_index=start_index,
                    end_index=end_index,
                    start_line_number=window[0].line_number,
                    end_line_number=window[-1].line_number,
                    text="\n".join(line.text for line in window),
                    normalized_text=normalize_text("".join(line.text for line in window)),
                )
            )
    return segments
