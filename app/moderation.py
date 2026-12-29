import re

MIN_LENGTH = 50
MAX_LENGTH = 2000
CAPS_RATIO = 0.7
MIN_LETTERS_FOR_CAPS = 10
BANNED_WORDS = ["idiot", "stupid", "moron", "damn", "crap"]
AGGRESSIVE_PHRASES = ["shut up", "i hate you"]


def contains(text: str, term: str) -> bool:
    # \b matches whole words only
    return re.search(rf"\b{re.escape(term)}\b", text, re.IGNORECASE) is not None


def is_shouting(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    if len(letters) < MIN_LETTERS_FOR_CAPS:
        return False
    capitals = sum(c.isupper() for c in letters)
    return capitals / len(letters) > CAPS_RATIO


def moderate(title: str, content: str) -> list[str]:
    reasons = []
    text = f"{title}\n{content}"
    length = len(content.strip())

    if length < MIN_LENGTH:
        reasons.append(f"Content must be at least {MIN_LENGTH} characters")
    if length > MAX_LENGTH:
        reasons.append(f"Content must be at most {MAX_LENGTH} characters")
    if any(contains(text, word) for word in BANNED_WORDS):
        reasons.append("Contains banned words")
    if is_shouting(title) or is_shouting(content):
        reasons.append("Too many capital letters")
    if "!!!" in text or any(contains(text, p) for p in AGGRESSIVE_PHRASES):
        reasons.append("Aggressive tone")

    return reasons
