import re

_TOKEN_RE = re.compile(r"\w+|[^\w\s]", re.UNICODE)


def count_text_tokens(text: str) -> int:
    return len(_TOKEN_RE.findall(text))
