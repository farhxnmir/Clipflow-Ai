
"""Command-line interface for Clipflow."""

import argparse
from pathlib import Path

from clipflow.generator import generate_draft


def main():
    parser = argparse.ArgumentParser(
        description="Generate social media captions from video transcripts."
    )

    parser.add_argument("transcript", help="Path to transcript text file")

    parser.add_argument(
        "--platform",
        choices=["instagram", "tiktok", "linkedin"],
        default="instagram",
    )

    args = parser.parse_args()

    try:
        transcript = Path(args.transcript).read_text(encoding="utf-8")
        draft = generate_draft(transcript, args.platform)

        print("\n=== CLIPFLOW HOOK IDEAS ===\n")

        for number, hook in enumerate(draft.hooks, 1):
            print(f"{number}. {hook}")

        print("\n=== GENERATED CAPTION ===\n")
        print(draft.caption)

    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
