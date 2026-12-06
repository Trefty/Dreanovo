"""Fail-closed target policy for the local laboratory only."""
from urllib.parse import urlsplit

ALLOWED = frozenset({"http://127.0.0.1:8000", "http://lab:8000"})

def validate_target(target: str) -> str:
    if not isinstance(target, str) or target not in ALLOWED:
        raise ValueError("Target outside the authorized local lab")
    parsed = urlsplit(target)
    if parsed.scheme != "http" or parsed.username or parsed.password:
        raise ValueError("Invalid target")
    return target
