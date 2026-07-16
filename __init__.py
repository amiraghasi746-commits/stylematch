"""StyleMatch -- rule-based outfit recommendation engine."""

from .models import ClothingItem, Wardrobe, ItemType, Season, Formality, Occasion
from .recommender import OutfitRecommender, Outfit
from .color_theory import color_pair_score, palette_score
from .ai_advisor import AIAdvisor

__version__ = "1.0.0"

__all__ = [
    "ClothingItem",
    "Wardrobe",
    "ItemType",
    "Season",
    "Formality",
    "Occasion",
    "OutfitRecommender",
    "Outfit",
    "color_pair_score",
    "palette_score",
    "AIAdvisor",
    "__version__",
]
