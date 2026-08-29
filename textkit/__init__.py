"""textkit: tiny text utilities (fight target repo)."""

import re

def slugify(text):
    """Turn a title into a url slug."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = text.strip('-')  # Remove leading/trailing hyphens
    return text


def truncate(text, limit):
    """Cut text to limit chars, adding an ellipsis when cut."""
    if len(text) <= limit:
        return text
    if limit <= 3:
        # Not enough room for ellipsis; just cut
        return text[:limit]
    return text[:limit-3] + "..."
