import pytest

from stylematch.models import (
    ClothingItem,
    Formality,
    ItemType,
    Occasion,
    Season,
    Wardrobe,
)
from stylematch.recommender import OutfitRecommender


@pytest.fixture
def sample_wardrobe():
    wardrobe = Wardrobe()
    wardrobe.add(ClothingItem(
        name="White Shirt", item_type=ItemType.TOP, color="white",
        formality=Formality.BUSINESS, season=Season.ALL_SEASON,
        occasions=[Occasion.WORK], favorite=True,
    ))
    wardrobe.add(ClothingItem(
        name="Graphic Tee", item_type=ItemType.TOP, color="orange",
        formality=Formality.CASUAL, season=Season.SUMMER,
        occasions=[Occasion.EVERYDAY], pattern="printed",
    ))
    wardrobe.add(ClothingItem(
        name="Navy Trousers", item_type=ItemType.BOTTOM, color="navy",
        formality=Formality.BUSINESS, season=Season.ALL_SEASON,
        occasions=[Occasion.WORK],
    ))
    wardrobe.add(ClothingItem(
        name="Ripped Jeans", item_type=ItemType.BOTTOM, color="blue",
        formality=Formality.CASUAL, season=Season.ALL_SEASON,
        occasions=[Occasion.EVERYDAY], pattern="distressed",
    ))
    wardrobe.add(ClothingItem(
        name="Black Shoes", item_type=ItemType.SHOES, color="black",
        formality=Formality.BUSINESS, occasions=[Occasion.WORK],
    ))
    return wardrobe


def test_recommend_returns_ranked_outfits(sample_wardrobe):
    recommender = OutfitRecommender(sample_wardrobe)
    outfits = recommender.recommend(top_n=3)
    assert len(outfits) > 0
    scores = [o.score for o in outfits]
    assert scores == sorted(scores, reverse=True)


def test_recommend_respects_occasion_filter(sample_wardrobe):
    recommender = OutfitRecommender(sample_wardrobe)
    outfits = recommender.recommend(occasion=Occasion.WORK, top_n=5)
    top_outfit = outfits[0]
    # The best "work" outfit should favor business-formality items.
    assert any(i.formality == Formality.BUSINESS for i in top_outfit.items)


def test_formality_mismatch_lowers_score(sample_wardrobe):
    recommender = OutfitRecommender(sample_wardrobe)
    business_shirt = sample_wardrobe.items[0]
    casual_jeans = sample_wardrobe.items[3]
    matching_trousers = sample_wardrobe.items[2]

    mismatched = recommender.score_outfit([business_shirt, casual_jeans])
    matched = recommender.score_outfit([business_shirt, matching_trousers])

    assert matched.breakdown["formality"] >= mismatched.breakdown["formality"]


def test_pattern_clash_penalty_applied(sample_wardrobe):
    recommender = OutfitRecommender(sample_wardrobe)
    graphic_tee = sample_wardrobe.items[1]
    ripped_jeans = sample_wardrobe.items[3]
    outfit = recommender.score_outfit([graphic_tee, ripped_jeans])
    assert outfit.breakdown["pattern_penalty"] > 0


def test_empty_wardrobe_returns_no_outfits():
    recommender = OutfitRecommender(Wardrobe())
    assert recommender.recommend() == []


def test_outfit_describe_contains_item_info(sample_wardrobe):
    recommender = OutfitRecommender(sample_wardrobe)
    outfits = recommender.recommend(top_n=1)
    description = outfits[0].describe()
    assert "|" in description
