"""
Data models for StyleMatch.

Defines the core ClothingItem and Wardrobe classes used across the
recommendation engine.
"""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field, asdict
from enum import Enum
from pathlib import Path
from typing import List, Optional


class ItemType(str, Enum):
    TOP = "top"
    BOTTOM = "bottom"
    DRESS = "dress"
    OUTERWEAR = "outerwear"
    SHOES = "shoes"
    ACCESSORY = "accessory"


class Season(str, Enum):
    SPRING = "spring"
    SUMMER = "summer"
    FALL = "fall"
    WINTER = "winter"
    ALL_SEASON = "all_season"


class Formality(str, Enum):
    CASUAL = "casual"
    SMART_CASUAL = "smart_casual"
    BUSINESS = "business"
    FORMAL = "formal"


class Occasion(str, Enum):
    WORK = "work"
    PARTY = "party"
    DATE = "date"
    SPORT = "sport"
    TRAVEL = "travel"
    EVERYDAY = "everyday"
    FORMAL_EVENT = "formal_event"


@dataclass
class ClothingItem:
    """A single clothing item in the user's wardrobe."""

    name: str
    item_type: ItemType
    color: str
    season: Season = Season.ALL_SEASON
    formality: Formality = Formality.CASUAL
    occasions: List[Occasion] = field(default_factory=list)
    pattern: str = "solid"          # solid, striped, plaid, floral, printed...
    material: Optional[str] = None
    favorite: bool = False
    id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])

    def to_dict(self) -> dict:
        d = asdict(self)
        d["item_type"] = self.item_type.value
        d["season"] = self.season.value
        d["formality"] = self.formality.value
        d["occasions"] = [o.value for o in self.occasions]
        return d

    @staticmethod
    def from_dict(data: dict) -> "ClothingItem":
        return ClothingItem(
            id=data.get("id", uuid.uuid4().hex[:8]),
            name=data["name"],
            item_type=ItemType(data["item_type"]),
            color=data["color"],
            season=Season(data.get("season", "all_season")),
            formality=Formality(data.get("formality", "casual")),
            occasions=[Occasion(o) for o in data.get("occasions", [])],
            pattern=data.get("pattern", "solid"),
            material=data.get("material"),
            favorite=data.get("favorite", False),
        )


class Wardrobe:
    """A collection of clothing items, persistable to JSON."""

    def __init__(self, items: Optional[List[ClothingItem]] = None):
        self.items: List[ClothingItem] = items or []

    def add(self, item: ClothingItem) -> ClothingItem:
        self.items.append(item)
        return item

    def remove(self, item_id: str) -> bool:
        before = len(self.items)
        self.items = [i for i in self.items if i.id != item_id]
        return len(self.items) < before

    def by_type(self, item_type: ItemType) -> List[ClothingItem]:
        return [i for i in self.items if i.item_type == item_type]

    def save(self, path: str | Path) -> None:
        path = Path(path)
        payload = {"items": [i.to_dict() for i in self.items]}
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    @staticmethod
    def load(path: str | Path) -> "Wardrobe":
        path = Path(path)
        if not path.exists():
            return Wardrobe()
        data = json.loads(path.read_text(encoding="utf-8"))
        items = [ClothingItem.from_dict(d) for d in data.get("items", [])]
        return Wardrobe(items)

    def __len__(self) -> int:
        return len(self.items)

    def __repr__(self) -> str:
        return f"Wardrobe({len(self.items)} items)"
