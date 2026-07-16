from stylematch.ai_advisor import AIAdvisor
from stylematch.models import ClothingItem, ItemType
from stylematch.recommender import Outfit


def test_advisor_unavailable_without_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    advisor = AIAdvisor(api_key=None)
    assert advisor.available is False


def test_fallback_explanation_persian():
    outfit = Outfit(
        items=[ClothingItem(name="Shirt", item_type=ItemType.TOP, color="white")],
        score=0.82,
        breakdown={"color": 0.9, "formality": 1.0, "season": 1.0, "occasion": 1.0,
                   "pattern_penalty": 0.0, "favorite_bonus": 0.0},
    )
    advisor = AIAdvisor(api_key=None)
    text = advisor.explain(outfit, language="fa")
    assert "0.82" in text
    assert "امتیاز" in text


def test_fallback_explanation_english():
    outfit = Outfit(
        items=[ClothingItem(name="Shirt", item_type=ItemType.TOP, color="white")],
        score=0.6,
        breakdown={"color": 0.5, "formality": 0.7, "season": 1.0, "occasion": 1.0,
                   "pattern_penalty": 0.0, "favorite_bonus": 0.0},
    )
    advisor = AIAdvisor(api_key=None)
    text = advisor.explain(outfit, language="en")
    assert "0.6" in text
    assert "score" in text.lower()
