from difflib import SequenceMatcher

from audio_ordering.models import MatchResult, ScriptSegment, TranscribedClip
from audio_ordering.script_parser import normalize_text


def similarity_score(left: str, right: str) -> float:
    if not left or not right:
        return 0.0
    return SequenceMatcher(None, left, right).ratio()


def match_clips_to_script_order(
    clips: list[TranscribedClip],
    segments: list[ScriptSegment],
    *,
    confidence_threshold: float = 0.55,
) -> list[MatchResult]:
    provisional: list[MatchResult] = []
    for clip in clips:
        normalized_transcript = normalize_text(clip.transcript_text)
        if not segments:
            provisional.append(MatchResult(0, clip, None, 0.0, True))
            continue

        score, best_segment = max(
            ((similarity_score(normalized_transcript, segment.normalized_text), segment) for segment in segments),
            key=lambda item: item[0],
        )
        provisional.append(
            MatchResult(
                order_index=0,
                clip=clip,
                segment=best_segment,
                score=score,
                low_confidence=score < confidence_threshold,
            )
        )

    collisions: dict[tuple[int, int], list[MatchResult]] = {}
    for match in provisional:
        if match.segment is None:
            continue
        collisions.setdefault((match.segment.start_index, match.segment.end_index), []).append(match)

    collision_ids: set[tuple[str, tuple[int, int]]] = set()
    for key, grouped_matches in collisions.items():
        if len(grouped_matches) <= 1:
            continue
        ranked_matches = sorted(grouped_matches, key=lambda item: item.score, reverse=True)
        for duplicate in ranked_matches[1:]:
            collision_ids.add((duplicate.clip.source_path.name, key))

    sorted_matches = sorted(
        provisional,
        key=lambda item: (
            item.segment.start_index if item.segment else 10**9,
            item.segment.end_index if item.segment else 10**9,
            item.low_confidence,
            -item.score,
            item.clip.source_path.name,
        ),
    )

    ordered_results: list[MatchResult] = []
    for order_index, match in enumerate(sorted_matches, start=1):
        collision_key = (
            match.clip.source_path.name,
            (match.segment.start_index, match.segment.end_index),
        ) if match.segment else None
        ordered_results.append(
            MatchResult(
                order_index=order_index,
                clip=match.clip,
                segment=match.segment,
                score=match.score,
                low_confidence=match.low_confidence or (collision_key in collision_ids),
            )
        )
    return ordered_results
