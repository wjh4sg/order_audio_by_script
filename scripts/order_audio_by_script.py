import argparse
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from audio_ordering.app import run_ordering


def main() -> None:
    parser = argparse.ArgumentParser(description="Order short audio clips against a script file.")
    parser.add_argument("--audio-dir", required=True, type=Path)
    parser.add_argument("--script-path", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()

    artifacts = run_ordering(
        audio_dir=args.audio_dir,
        script_path=args.script_path,
        output_dir=args.output_dir,
        execute=args.execute,
    )
    print(f"Preview CSV: {artifacts.preview_csv}")
    print(f"Preview Markdown: {artifacts.preview_markdown}")
    if args.execute:
        print(f"Sorted audio dir: {artifacts.sorted_audio_dir}")


if __name__ == "__main__":
    main()
