import pytest
from app.moderation import moderate


def test_polite_post_is_approved():
    assert moderate("Hello", "This is a kind post. " * 14) == []


def test_short_caps_post_gets_both_reasons():
    assert len(moderate("Hi", "THIS IS VERY BAD NOW")) == 2


def test_profanity_is_flagged():
    content = "You are an idiot and everyone reading this post knows it."
    assert moderate("Hello", content) == ["Contains banned words"]


def test_banned_word_inside_another_word_is_allowed():
    content = "I keep all of my holiday photos in a scrapbook at home."
    assert moderate("Hello", content) == []


@pytest.mark.parametrize("length, approved", [(49, False), (50, True), (2000, True), (2001, False)])
def test_length_limits(length, approved):
    assert (moderate("Hello", "a" * length) == []) is approved


@pytest.mark.parametrize("content", [
    "I cannot believe the bus was late again this morning, fix it now!!!",
    "Please just shut up about the match, nobody here wants to hear it again.",
])
def test_aggressive_tone_is_flagged(content):
    assert moderate("Hello", content) == ["Aggressive tone"]
