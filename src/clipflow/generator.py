
"""Generate social media hooks and captions from video transcripts."""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Draft:
    hooks: list[str]
    caption: str


PLATFORM_TAGS = {
    "instagram": "#contentcreator #reels #videomarketing",
    "tiktok": "#creator #videotips #learnontiktok",
    "linkedin": "#contentstrategy #videomarketing",
}


def generate_draft(transcript: str, platform: str = "instagram") -> Draft:
    """Create editable hooks and captions from a transcript."""

    platform = platform.lower().strip()

    if platform not in PLATFORM_TAGS:
        raise ValueError(f"Unsupported platform: {platform}")

    sentences = [
        s.strip(" .!?")
        for s in re.split(r"(?<=[.!?])\s+", transcript.strip())
        if s.strip(" .!?")
    ]

    if not sentences:
        raise ValueError("Transcript cannot be empty.")

    first = sentences[0]
    longest = max(sentences, key=len)

    hooks = [
        f"Here's the idea: {first}",
        f"What creators should know: {longest}",
        f"Save this for later: {first}",
    ]

    caption = (
        f"{first}.\n\n{longest}.\n\n"
        f"Share this with someone who needs it.\n\n"
        f"{PLATFORM_TAGS[platform]}"
    )

    return Draft(hooks=hooks, caption=caption)
