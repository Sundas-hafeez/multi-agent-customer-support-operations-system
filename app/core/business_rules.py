"""Business rules that apply to both AI and fallback classification."""
import re

# Money disputes and security problems always need a human.
SENSITIVE_PATTERN = re.compile(
    r"\b(charged (me )?(twice|two times)|double[- ]charged?|"
    r"wrong(ly)? charged?|unauthori[sz]ed|fraud|hacked|stolen|"
    r"refund (has not|hasn't|not) (arrived|come|been received)|"
    r"(not|never) (received|got) (my |a |the )?refund)\b"
)


def normalize(message: str) -> str:
    return message.lower().replace("\u2019", "'")


def requires_human(message: str, category: str, priority: str) -> bool:
    return (
        priority == "high"
        or category == "complaint"
        or SENSITIVE_PATTERN.search(normalize(message)) is not None
    )
