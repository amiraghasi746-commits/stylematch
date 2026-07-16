"""
Command-line interface for StyleMatch.

Usage:
    python -m stylematch.cli add
    python -m stylematch.cli list
    python -m stylematch.cli recommend --occasion work --season winter
    python -m stylematch.cli explain --occasion party --ai
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .ai_advisor import AIAdvisor
from .models import ClothingItem, Formality, ItemType, Occasion, Season, Wardrobe
from .recommender import OutfitRecommender

DEFAULT_WARDROBE_PATH = Path("wardrobe.json")


def cmd_add(args: argparse.Namespace) -> None:
    wardrobe = Wardrobe.load(args.file)
    item = ClothingItem(
        name=args.name,
        item_type=ItemType(args.type),
        color=args.color,
        season=Season(args.season),
        formality=Formality(args.formality),
        occasions=[Occasion(o) for o in (args.occasions or [])],
        pattern=args.pattern,
        favorite=args.favorite,
    )
    wardrobe.add(item)
    wardrobe.save(args.file)
    print(f"Added: {item.name} ({item.id}) -> {args.file}")


def cmd_list(args: argparse.Namespace) -> None:
    wardrobe = Wardrobe.load(args.file)
    if not wardrobe.items:
        print("Wardrobe is empty. Use 'add' to add items.")
        return
    for item in wardrobe.items:
        star = "★" if item.favorite else " "
        print(f"[{item.id}] {star} {item.item_type.value:10} {item.color:10} {item.name}")


def cmd_recommend(args: argparse.Namespace) -> None:
    wardrobe = Wardrobe.load(args.file)
    if len(wardrobe) < 2:
        print("Add at least two items (e.g. a top and a bottom) before requesting recommendations.")
        return

    recommender = OutfitRecommender(wardrobe)
    season = Season(args.season) if args.season else None
    occasion = Occasion(args.occasion) if args.occasion else None

    outfits = recommender.recommend(
        season=season, occasion=occasion, top_n=args.top_n, include_outerwear=args.outerwear
    )

    if not outfits:
        print("No outfit combinations could be built from the current wardrobe.")
        return

    advisor = AIAdvisor() if args.ai else None

    for rank, outfit in enumerate(outfits, start=1):
        print(f"\n#{rank}  score={outfit.score}")
        print("  " + outfit.describe())
        print(f"  breakdown: {outfit.breakdown}")
        if advisor:
            print("  advisor:", advisor.explain(outfit, language=args.lang))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="stylematch", description="AI-assisted outfit recommender")
    parser.add_argument("--file", default=str(DEFAULT_WARDROBE_PATH), help="Path to wardrobe JSON file")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a clothing item to the wardrobe")
    p_add.add_argument("name")
    p_add.add_argument("--type", required=True, choices=[t.value for t in ItemType])
    p_add.add_argument("--color", required=True)
    p_add.add_argument("--season", default=Season.ALL_SEASON.value, choices=[s.value for s in Season])
    p_add.add_argument("--formality", default=Formality.CASUAL.value, choices=[f.value for f in Formality])
    p_add.add_argument("--occasions", nargs="*", choices=[o.value for o in Occasion])
    p_add.add_argument("--pattern", default="solid")
    p_add.add_argument("--favorite", action="store_true")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List all wardrobe items")
    p_list.set_defaults(func=cmd_list)

    p_rec = sub.add_parser("recommend", help="Get outfit recommendations")
    p_rec.add_argument("--season", choices=[s.value for s in Season])
    p_rec.add_argument("--occasion", choices=[o.value for o in Occasion])
    p_rec.add_argument("--top-n", type=int, default=5, dest="top_n")
    p_rec.add_argument("--outerwear", action="store_true", help="Include outerwear layer in combinations")
    p_rec.add_argument("--ai", action="store_true", help="Use Anthropic API for natural-language explanations")
    p_rec.add_argument("--lang", default="fa", choices=["fa", "en"])
    p_rec.set_defaults(func=cmd_recommend)

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
