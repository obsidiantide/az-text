import re

def upper(text: str) -> str:
    """Linguistically accurate uppercase for Azerbaijani."""
    text = text.replace('i', 'İ').replace('ı', 'I')
    return text.upper()

def lower(text: str) -> str:
    """Linguistically accurate lowercase for Azerbaijani."""
    text = text.replace('İ', 'i').replace('I', 'ı')
    return text.lower()

def title(text: str) -> str:
    """Title case with Azerbaijani I/İ rules: first letter of each word upper, rest lower.

    >>> title("iLHAM əliyev, ışıq")
    'İlham Əliyev, Işıq'
    """
    def _word(match: "re.Match[str]") -> str:
        word = match.group(0)
        return upper(word[0]) + lower(word[1:])

    return re.sub(r"[^\W\d_]+", _word, text)

_SLUG_TABLE = str.maketrans({
    'ə': 'e', 'ğ': 'g', 'ı': 'i', 'ö': 'o', 'ü': 'u', 'ç': 'c', 'ş': 's',
    'Ə': 'e', 'Ğ': 'g', 'İ': 'i', 'I': 'i', 'Ö': 'o', 'Ü': 'u', 'Ç': 'c', 'Ş': 's'
})

def slugify(text: str) -> str:
    """SEO-friendly slugify that correctly handles Azerbaijani characters."""
    text = lower(text).translate(_SLUG_TABLE)
    # Remove all non-word characters and replace spaces with hyphens
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text).strip('-')
    return text
