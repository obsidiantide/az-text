import re
from decimal import Decimal, InvalidOperation
from typing import List, Tuple, Union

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

def amount_to_words(amount: int) -> str:
    """Converts non-negative integer amounts to written Azerbaijani words."""
    if isinstance(amount, bool) or not isinstance(amount, int):
        raise TypeError("amount must be an integer")
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if amount == 0:
        return "sıfır"
        
    ones = ["", "bir", "iki", "üç", "dörd", "beş", "altı", "yeddi", "səkkiz", "doqquz"]
    tens = ["", "on", "iyirmi", "otuz", "qırx", "əlli", "altmış", "yetmiş", "səksən", "doxsan"]
    
    def convert_less_than_1000(n: int) -> str:
        words = []
        h = n // 100
        if h > 0:
            if h > 1:
                words.append(ones[h])
            words.append("yüz")
        t = (n % 100) // 10
        o = n % 10
        if t > 0:
            words.append(tens[t])
        if o > 0:
            words.append(ones[o])
        return " ".join(words)

    if amount >= 10**15:
        raise ValueError("amount must be less than 10**15")

    result = []

    trillions = amount // 10**12
    if trillions > 0:
        result.append(convert_less_than_1000(trillions))
        result.append("trilyon")

    billions = (amount % 10**12) // 1000000000
    if billions > 0:
        result.append(convert_less_than_1000(billions))
        result.append("milyard")

    millions = (amount % 1000000000) // 1000000
    if millions > 0:
        result.append(convert_less_than_1000(millions))
        result.append("milyon")
    
    thousands = (amount % 1000000) // 1000
    if thousands > 0:
        if thousands > 1:
            result.append(convert_less_than_1000(thousands))
        result.append("min")
        
    remainder = amount % 1000
    if remainder > 0:
        result.append(convert_less_than_1000(remainder))
        
    return " ".join(result).strip()


_WORD_VALUES = {
    "bir": 1, "iki": 2, "üç": 3, "dörd": 4, "beş": 5, "altı": 6, "yeddi": 7,
    "səkkiz": 8, "doqquz": 9,
    "on": 10, "iyirmi": 20, "otuz": 30, "qırx": 40, "əlli": 50, "altmış": 60,
    "yetmiş": 70, "səksən": 80, "doxsan": 90,
}
_SCALE_WORDS = {
    "min": 10**3, "milyon": 10**6, "milyard": 10**9, "trilyon": 10**12,
}


def words_to_amount(words: str) -> int:
    """Parses Azerbaijani number words back to an integer (inverse of ``amount_to_words``).

    >>> words_to_amount("yüz iyirmi üç")
    123
    >>> words_to_amount("min")
    1000

    Raises ``ValueError`` for anything ``amount_to_words`` would not produce.
    """
    if not isinstance(words, str):
        raise TypeError("words must be a string")
    tokens = lower(words).split()
    if not tokens:
        raise ValueError("words must not be empty")
    if tokens == ["sıfır"]:
        return 0

    total = 0
    group = 0
    for token in tokens:
        if token in _WORD_VALUES:
            group += _WORD_VALUES[token]
        elif token == "yüz":
            if group >= 10:
                raise ValueError("invalid number words: %r" % words)
            group = (group or 1) * 100
        elif token in _SCALE_WORDS:
            if group == 0 and token != "min":
                raise ValueError("invalid number words: %r" % words)
            total += (group or 1) * _SCALE_WORDS[token]
            group = 0
        else:
            raise ValueError("unknown word: %r" % token)
    total += group

    # The canonical spelling is the only valid one; this rejects bad ordering
    # such as "beş iyirmi" or "min milyon".
    if total >= 10**15 or amount_to_words(total) != " ".join(tokens):
        raise ValueError("invalid number words: %r" % words)
    return total


_ORDINAL_SUFFIXES = {
    "a": "ıncı", "ı": "ıncı",
    "e": "inci", "ə": "inci", "i": "inci",
    "o": "uncu", "u": "uncu",
    "ö": "üncü", "ü": "üncü",
}
_VOWELS = "aıoueəiöü"


def ordinal_to_words(number: int) -> str:
    """Converts a positive integer to a written Azerbaijani ordinal ("iyirmi beşinci")."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be an integer")
    if number < 1:
        raise ValueError("number must be positive")

    words = amount_to_words(number)
    last_vowel = next(ch for ch in reversed(words) if ch in _VOWELS)
    suffix = _ORDINAL_SUFFIXES[last_vowel]
    if words[-1] in _VOWELS:
        suffix = suffix[1:]  # drop the leading vowel after a vowel-final stem
    return words + suffix


def words_to_ordinal(words: str) -> int:
    """Parses an Azerbaijani ordinal back to a positive integer (inverse of ``ordinal_to_words``).

    >>> words_to_ordinal("iyirmi beşinci")
    25
    >>> words_to_ordinal("birinci")
    1

    Raises ``ValueError`` for anything ``ordinal_to_words`` would not produce.
    """
    if not isinstance(words, str):
        raise TypeError("words must be a string")
    text = " ".join(lower(words).split())
    if not text:
        raise ValueError("words must not be empty")

    for suffix in sorted(set(_ORDINAL_SUFFIXES.values()) | {s[1:] for s in _ORDINAL_SUFFIXES.values()}, key=len, reverse=True):
        if not text.endswith(suffix):
            continue
        try:
            number = words_to_amount(text[: -len(suffix)])
        except ValueError:
            continue
        if number >= 1 and ordinal_to_words(number) == text:
            return number
    raise ValueError("invalid ordinal words: %r" % words)


def currency_to_words(amount: Union[int, float, str, Decimal]) -> str:
    """Writes a manat amount in words with qəpik ("iki manat əlli qəpik").

    Accepts an int (whole manats), or a float/str/Decimal with up to two decimals.
    """
    if isinstance(amount, bool) or not isinstance(amount, (int, float, str, Decimal)):
        raise TypeError("amount must be a number")
    try:
        value = Decimal(str(amount))
    except InvalidOperation:
        raise ValueError("amount is not a valid number") from None
    if not value.is_finite():
        raise ValueError("amount must be finite")
    if value < 0:
        raise ValueError("amount must be non-negative")
    if value != value.quantize(Decimal("0.01")):
        raise ValueError("amount must have at most two decimal places")

    total_qepik = int(value * 100)
    manat, qepik = divmod(total_qepik, 100)
    parts = []
    if manat or not qepik:
        parts.append(amount_to_words(manat) + " manat")
    if qepik:
        parts.append(amount_to_words(qepik) + " qəpik")
    return " ".join(parts)


def words_to_currency(words: str) -> Decimal:
    """Parses a phrase made by `currency_to_words` back into a Decimal amount.

    "iki manat əlli qəpik" -> Decimal("2.50"); "on qəpik" -> Decimal("0.10").
    Raises ValueError for anything that is not a valid manat/qəpik phrase.
    """
    if not isinstance(words, str):
        raise TypeError("words must be a string")
    tokens = words.split()
    if not tokens:
        raise ValueError("invalid currency words: %r" % words)

    manat_words: List[str] = []
    qepik_words: List[str] = []
    seen_manat = seen_qepik = False
    current: List[str] = []
    for token in tokens:
        unit = token.lower()
        if unit == "manat" and not seen_manat and not seen_qepik:
            manat_words, current, seen_manat = current, [], True
        elif unit in ("qəpik", "qepik") and not seen_qepik:
            qepik_words, current, seen_qepik = current, [], True
        else:
            current.append(token)
    if current or not (seen_manat or seen_qepik):
        raise ValueError("invalid currency words: %r" % words)
    if (seen_manat and not manat_words) or (seen_qepik and not qepik_words):
        raise ValueError("invalid currency words: %r" % words)

    manat = words_to_amount(" ".join(manat_words)) if seen_manat else 0
    qepik = words_to_amount(" ".join(qepik_words)) if seen_qepik else 0
    if qepik > 99:
        raise ValueError("qəpik part must be below 100: %r" % words)
    return Decimal(manat * 100 + qepik) / 100


_ALPHABET = "abcçdeəfgğhxıijkqlmnoöprsştuüvyz"
_ALPHABET_INDEX = {ch: i for i, ch in enumerate(_ALPHABET)}


def sort_key(text: str) -> Tuple[Tuple[int, int], ...]:
    """Collation key following the Azerbaijani Latin alphabet order.

    Case-insensitive. Characters outside the alphabet (digits, punctuation,
    spaces) sort before letters, ordered by code point.

    >>> sorted(["zebra", "çay", "cay", "şəhər", "sular"], key=sort_key)
    ['cay', 'çay', 'sular', 'şəhər', 'zebra']
    """
    key = []
    for ch in lower(text):
        idx = _ALPHABET_INDEX.get(ch)
        key.append((1, idx) if idx is not None else (0, ord(ch)))
    return tuple(key)
