import json
import tempfile
from pathlib import Path

import pytest

from stylematch.models import ClothingItem, Formality, ItemType, Occasion, Season, Wardrobe


def make_item(**overrides):
    defaults = dict(name="Test Shirt", item_type=ItemType.TOP, color="blue")
    defaults.update(overrides)
    return ClothingItem(**defaults)


def test_clothing_item_defaults():
    item = make_item()
    assert item.season == Season.ALL_SEASON
    assert item.formality == Formality.CASUAL
    assert item.pattern == "solid"
    assert len(item.id) == 8


def test_clothing_item_roundtrip_dict():
    item = make_item(
        season=Season.WINTER,
        formality=Formality.FORMAL,
        occasions=[Occasion.WORK, Occasion.FORMAL_EVENT],
        pattern="striped",
        favorite=True,
    )
    data = item.to_dict()
    restored = ClothingItem.from_dict(data)
    assert restored.name == item.name
    assert restored.season == Season.WINTER
    assert restored.formality == Formality.FORMAL
    assert Occasion.WORK in restored.occasions
    assert restored.pattern == "striped"
    assert restored.favorite is True
    assert restored.id == item.id


def test_wardrobe_add_and_remove():
    wardrobe = Wardrobe()
    item = wardrobe.add(make_item())
    assert len(wardrobe) == 1
    assert wardrobe.remove(item.id) is True
    assert len(wardrobe) == 0
    assert wardrobe.remove("nonexistent") is False


def test_wardrobe_by_type():
    wardrobe = Wardrobe()
    wardrobe.add(make_item(name="Top1", item_type=ItemType.TOP))
    wardrobe.add(make_item(name="Bottom1", item_type=ItemType.BOTTOM))
    tops = wardrobe.by_type(ItemType.TOP)
    assert len(tops) == 1
    assert tops[0].name == "Top1"


def test_wardrobe_save_and_load_roundtrip():
    wardrobe = Wardrobe()
    wardrobe.add(make_item(name="Persisted Shirt"))
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "wardrobe.json"
        wardrobe.save(path)
        assert path.exists()

        loaded = Wardrobe.load(path)
        assert len(loaded) == 1
        assert loaded.items[0].name == "Persisted Shirt"


def test_wardrobe_load_missing_file_returns_empty():
    loaded = Wardrobe.load("/nonexistent/path/does_not_exist.json")
    assert len(loaded) == 0
