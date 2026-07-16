"""
Optional AI advisor.

If an ANTHROPIC_API_KEY is present, this module asks Claude to turn a
scored outfit combination into a short, friendly styling explanation
(in Persian or English). This is entirely optional -- the core
recommendation engine works without any API key or internet access.
"""

from __future__ import annotations

import os
from typing import Optional

from .recommender import Outfit

try:
    import anthropic  # type: ignore
    _HAS_SDK = True
except ImportError:
    _HAS_SDK = False


class AIAdvisor:
    """Wraps the Anthropic API to explain outfit picks in natural language."""

    def __init__(self, api_key: Optional[str] = None, model: str = "claude-sonnet-4-5"):
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        self.model = model
        self._client = None
        if _HAS_SDK and self.api_key:
            self._client = anthropic.Anthropic(api_key=self.api_key)

    @property
    def available(self) -> bool:
        return self._client is not None

    def explain(self, outfit: Outfit, language: str = "fa") -> str:
        """
        Ask Claude for a short natural-language explanation of why an
        outfit works. Falls back to a rule-based explanation if no API
        key / SDK is available.
        """
        if not self.available:
            return self._fallback_explanation(outfit, language)

        items_desc = "\n".join(
            f"- {i.item_type.value}: {i.color} {i.name} ({i.pattern}, {i.formality.value})"
            for i in outfit.items
        )
        lang_note = "پاسخ را به فارسی و در دو یا سه جمله بده." if language == "fa" else \
            "Answer in English, in two or three sentences."

        prompt = (
            "You are a friendly personal stylist. Explain briefly why the "
            f"following outfit combination works well together.\n\n{items_desc}\n\n"
            f"Overall match score: {outfit.score}\n{lang_note}"
        )

        try:
            response = self._client.messages.create(
                model=self.model,
                max_tokens=300,
                messages=[{"role": "user", "content": prompt}],
            )
            return "".join(
                block.text for block in response.content if getattr(block, "type", "") == "text"
            ).strip()
        except Exception as exc:  # network / auth errors -> graceful fallback
            return self._fallback_explanation(outfit, language) + f"\n[AI advisor unavailable: {exc}]"

    @staticmethod
    def _fallback_explanation(outfit: Outfit, language: str) -> str:
        b = outfit.breakdown
        if language == "fa":
            return (
                f"امتیاز کلی این ترکیب {outfit.score} از ۱ است. "
                f"هماهنگی رنگ: {b['color']}, تناسب رسمیت: {b['formality']}, "
                f"تناسب فصل: {b['season']}."
            )
        return (
            f"Overall match score: {outfit.score}/1. "
            f"Color harmony: {b['color']}, formality fit: {b['formality']}, "
            f"season fit: {b['season']}."
        )
