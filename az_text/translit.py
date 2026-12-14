import re

CYRILLIC_TO_LATIN = {
    'А': 'A', 'Б': 'B', 'В': 'V', 'Г': 'Q', 'Ғ': 'Ğ', 'Д': 'D', 'Е': 'E', 'Ә': 'Ə',
    'Ж': 'J', 'З': 'Z', 'И': 'İ', 'Й': 'Y', 'Ј': 'Y', 'К': 'K', 'Ҝ': 'G', 'Л': 'L',
    'М': 'M', 'Н': 'N', 'О': 'O', 'Ө': 'Ö', 'П': 'P', 'Р': 'R', 'С': 'S', 'Т': 'T',
    'У': 'U', 'Ү': 'Ü', 'Ф': 'F', 'Х': 'X', 'Һ': 'H', 'Ц': 'Ts', 'Ч': 'Ç', 'Ҹ': 'C',
    'Ш': 'Ş', 'Щ': 'Şç', 'Ы': 'I', 'Э': 'E', 'Ю': 'Yu', 'Я': 'Ya',
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'q', 'ғ': 'ğ', 'д': 'd', 'е': 'e', 'ә': 'ə',
    'ж': 'j', 'з': 'z', 'и': 'i', 'й': 'y', 'ј': 'y', 'к': 'k', 'ҝ': 'g', 'л': 'l',
    'м': 'm', 'н': 'n', 'о': 'o', 'ө': 'ö', 'п': 'p', 'р': 'r', 'с': 's', 'т': 't',
    'у': 'u', 'ү': 'ü', 'ф': 'f', 'х': 'x', 'һ': 'h', 'ц': 'ts', 'ч': 'ç', 'ҹ': 'c',
    'ш': 'ş', 'щ': 'şç', 'ы': 'ı', 'э': 'e', 'ю': 'yu', 'я': 'ya'
}

LATIN_TO_CYRILLIC = {
    'A': 'А', 'B': 'Б', 'V': 'В', 'Q': 'Г', 'Ğ': 'Ғ', 'D': 'Д', 'E': 'Е', 'Ə': 'Ә',
    'J': 'Ж', 'Z': 'З', 'İ': 'И', 'Y': 'Ј', 'K': 'К', 'G': 'Ҝ', 'L': 'Л', 'M': 'М',
    'N': 'Н', 'O': 'О', 'Ö': 'Ө', 'P': 'П', 'R': 'Р', 'S': 'С', 'T': 'Т', 'U': 'У',
    'Ü': 'Ү', 'F': 'Ф', 'X': 'Х', 'H': 'Һ', 'Ç': 'Ч', 'C': 'Ҹ', 'Ş': 'Ш', 'I': 'Ы',
    'a': 'а', 'b': 'б', 'v': 'в', 'q': 'г', 'ğ': 'ғ', 'd': 'д', 'e': 'е', 'ə': 'ә',
    'j': 'ж', 'z': 'з', 'i': 'и', 'y': 'ј', 'k': 'к', 'g': 'ҝ', 'l': 'л', 'm': 'м',
    'n': 'н', 'o': 'о', 'ö': 'ө', 'p': 'п', 'r': 'р', 's': 'с', 't': 'т', 'u': 'у',
    'ü': 'ү', 'f': 'ф', 'x': 'х', 'h': 'һ', 'ç': 'ч', 'c': 'ҹ', 'ş': 'ш', 'ı': 'ы'
}

_CYRILLIC_TO_LATIN_TABLE = str.maketrans(CYRILLIC_TO_LATIN)
_LATIN_TO_CYRILLIC_TABLE = str.maketrans(LATIN_TO_CYRILLIC)

def cyrillic_to_latin(text: str) -> str:
    """Transliterator for Azerbaijani Cyrillic to Latin."""
    return text.translate(_CYRILLIC_TO_LATIN_TABLE)

_CYRILLIC_DIGRAPHS = {
    'şç': 'щ', 'ts': 'ц', 'yu': 'ю', 'ya': 'я',
}
_DIGRAPH_RE = re.compile('|'.join(_CYRILLIC_DIGRAPHS), re.IGNORECASE)


def _replace_digraph(match: "re.Match[str]") -> str:
    found = match.group(0)
    result = _CYRILLIC_DIGRAPHS[found.lower()]
    # "Ts" and "Ya" capitalise the Cyrillic letter; "TS" and "YA" are all caps.
    return result.upper() if found[0].isupper() else result


def latin_to_cyrillic(text: str, digraphs: bool = False) -> str:
    """Transliterator for Azerbaijani Latin to Cyrillic.

    With ``digraphs=True`` the sequences ``ts``, ``yu``, ``ya`` and ``şç`` are
    mapped to the single letters ц, ю, я and щ (case-preserving). This is opt-in
    because the sequences are ambiguous in ordinary words (e.g. "tsunami" vs "t"+"s").
    """
    if digraphs:
        text = _DIGRAPH_RE.sub(_replace_digraph, text)
    return text.translate(_LATIN_TO_CYRILLIC_TABLE)
