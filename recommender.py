"""
Outfit recommendation engine.

Combines color theory, formality matching, seasonal fit, occasion fit
and pattern-clash avoidance into a single scored ranking of possible
outfit combinations built from the user's wardrobe.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import List, Optional

from .color_theory import palette_score, is_neutral
from .models import ClothingItem, ItemType, Occasion, Season, Wardrobe

FORMALITY_ORDER = ["casual", "smart_casual", "business", "formal"]


@dataclass
class Outfit:
    items: List[ClothingItem]
    score: float
    breakdown: dict

    def describe(self) -> str:
        parts = [f"{i.item_type.value}: {i.color} {i.name}" for i in self.items]
        return " | ".join(parts)


class OutfitRecommender:
    """Generates and ranks outfit combinations from a Wardrobe."""

    def __init__(self, wardrobe: Wardrobe):
        self.wardrobe = wardrobe

    def _formality_gap(self, items: List[ClothingItem]) -> float:
        idxs = [FORMALITY_ORDER.index(i.formality.value) for i in items]
        return max(idxs) - min(idxs)

    def _season_match(self, items: List[ClothingItem], season: Optional[Season]) -> float:
        if season is None:
            return 1.0
        matches = sum(
            1 for i in items if i.season == season or i.season == Season.ALL_SEASON
        )
        return matches / len(items)

    def _occasion_match(self, items: List[ClothingItem], occasion: Optional[Occasion]) -> float:
        if occasion is None:
            return 1.0
        matches = sum(1 for i in items if occasion in i.occasions or not i.occasions)
        return matches / len(items)

    def _pattern_penalty(self, items: List[ClothingItem]) -> float:
        patterned = [i for i in items if i.pattern != "solid"]
        if len(patterned) <= 1:
            return 0.0
        # Two or more bold patterns together is usually a clash.
        return 0.25 * (len(patterned) - 1)

    def _favorite_bonus(self, items: List[ClothingItem]) -> float:
        return 0.05 * sum(1 for i in items if i.favorite)

    def score_outfit(
        self,
        items: List[ClothingItem],
        season: Optional[Season] = None,
        occasion: Optional[Occasion] = None,
    ) -> Outfit:
        colors = [i.color for i in items]
        color_score = palette_score(colors)

        gap = self._formality_gap(items)
        formality_score = max(0.0, 1.0 - 0.3 * gap)

        season_score = self._season_match(items, season)
        occasion_score = self._occasion_match(items, occasion)
        pattern_penalty = self._pattern_penalty(items)
        favorite_bonus = self._favorite_bonus(items)

        raw = (
            0.35 * color_score
            + 0.25 * formality_score
            + 0.15 * season_score
            + 0.15 * occasion_score
            - pattern_penalty
            + favorite_bonus
        )
        final = max(0.0, min(1.0, raw))

        breakdown = {
            "color": round(color_score, 2),
            "formality": round(formality_score, 2),
            "season": round(season_score, 2),
            "occasion": round(occasion_score, 2),
            "pattern_penalty": round(pattern_penalty, 2),
            "favorite_bonus": round(favorite_bonus, 2),
        }
        return Outfit(items=list(items), score=round(final, 3), breakdown=breakdown)

    def recommend(
        self,
        season: Optional[Season] = None,
        occasion: Optional[Occasion] = None,
        top_n: int = 5,
        include_outerwear: bool = False,
    ) -> List[Outfit]:
        """
        Build every plausible top+bottom(+shoes)(+outerwear) combination
        (or dress-based combination) and return the top_n highest scoring
        outfits.
        """
        tops = self.wardrobe.by_type(ItemType.TOP)
        bottoms = self.wardrobe.by_type(ItemType.BOTTOM)
        dresses = self.wardrobe.by_type(ItemType.DRESS)
        shoes = self.wardrobe.by_type(ItemType.SHOES) or [None]
        outerwear = self.wardrobe.by_type(ItemType.OUTERWEAR) or [None]

        candidates: List[List[ClothingItem]] = []

        for top, bottom, shoe in product(tops, bottoms, shoes):
            combo = [top, bottom] + ([shoe] if shoe else [])
            candidates.append(combo)

        for dress, shoe in product(dresses, shoes):
            combo = [dress] + ([shoe] if shoe else [])
            candidates.append(combo)

        if include_outerwear:
            extended = []
            for combo in candidates:
                for outer in outerwear:
                    if outer:
                        extended.append(combo + [outer])
            candidates.extend(extended)

        outfits = [
            self.score_outfit(combo, season=season, occasion=occasion)
            for combo in candidates
            if combo
        ]
        outfits.sort(key=lambda o: o.score, reverse=True)
        return outfits[:top_n]
