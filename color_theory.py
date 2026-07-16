"""
Lightweight color theory engine used to score how well two colors pair
together in an outfit. No external dependencies -- pure Python.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

# Approximate hue positions (0-360) for common clothing color names.
COLOR_HUES: Dict[str, int] = {
    "red": 0, "maroon": 350, "burgundy": 345, "pink": 330, "magenta": 300,
    "purple": 270, "violet": 260, "lavender": 250, "navy": 225, "blue": 210,
    "teal": 180, "turquoise": 175, "mint": 150, "green": 120, "olive": 80,
    "khaki": 55, "yellow": 50, "mustard": 45, "gold": 42, "orange": 30,
    "coral": 15, "brown": 25, "tan": 35, "beige": 40, "cream": 45,
}

# Colors treated as neutral -- they harmonize with almost everything.
NEUTRALS = {"black", "white", "gray", "grey", "beige", "cream", "navy", "denim", "charcoal"}


def _hue(color: str) -> int | None:
    return COLOR_HUES.get(color.lower().strip())


def is_neutral(color: str) -> bool:
    return color.lower().strip() in NEUTRALS


def hue_distance(h1: int, h2: int) -> int:
    diff = abs(h1 - h2) % 360
    return min(diff, 360 - diff)


def color_pair_score(color_a: str, color_b: str) -> Tuple[float, str]:
    """
    Score how well two colors work together.

    Returns a tuple of (score 0-1, short reason in Persian/English mix
    handled by caller). Higher is better.
    """
    a, b = color_a.lower().strip(), color_b.lower().strip()

    if a == b:
        return 0.75, "monochrome"

    if is_neutral(a) or is_neutral(b):
        return 0.9, "neutral-pairing"

    ha, hb = _hue(a), _hue(b)
    if ha is None or hb is None:
        # Unknown color name: assume moderate compatibility.
        return 0.55, "unknown-color"

    dist = hue_distance(ha, hb)

    if dist <= 20:
        return 0.7, "analogous"
    if 150 <= dist <= 210:
        return 0.85, "complementary"
    if 100 <= dist < 150 or 210 < dist <= 260:
        return 0.55, "contrasting"
    return 0.4, "clashing"


def palette_score(colors: List[str]) -> float:
    """Average pairwise score across all colors in an outfit."""
    if len(colors) < 2:
        return 1.0
    scores = []
    for i in range(len(colors)):
        for j in range(i + 1, len(colors)):
            s, _ = color_pair_score(colors[i], colors[j])
            scores.append(s)
    return sum(scores) / len(scores) if scores else 1.0
