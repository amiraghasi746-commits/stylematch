from stylematch.color_theory import (
    color_pair_score,
    hue_distance,
    is_neutral,
    palette_score,
)


def test_is_neutral():
    assert is_neutral("black")
    assert is_neutral("White")
    assert not is_neutral("red")


def test_hue_distance_wraps_around():
    assert hue_distance(10, 350) == 20
    assert hue_distance(0, 0) == 0
    assert hue_distance(0, 180) == 180


def test_color_pair_score_same_color_is_monochrome():
    score, reason = color_pair_score("blue", "blue")
    assert reason == "monochrome"
    assert 0 < score < 1


def test_color_pair_score_neutral_always_high():
    score, reason = color_pair_score("black", "red")
    assert reason == "neutral-pairing"
    assert score >= 0.8


def test_color_pair_score_unknown_color_moderate():
    score, reason = color_pair_score("chartreuse-plaid-thing", "blue")
    assert reason == "unknown-color"
    assert 0 < score < 1


def test_palette_score_single_color_is_perfect():
    assert palette_score(["blue"]) == 1.0


def test_palette_score_multiple_colors_averages():
    score = palette_score(["black", "white", "red"])
    assert 0 <= score <= 1
