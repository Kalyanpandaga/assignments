import re

def validate_url(url: str) -> bool:
    pattern = re.compile(r"^(http|https)://[\w.-]+(?:\.[\w\.-]+)+(?:[/?#][^\s]*)?$")
    return bool(pattern.match(url))