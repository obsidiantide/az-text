import re

from hypothesis import given, strategies as st

from az_text import (
    LATIN_TO_CYRILLIC,
    cyrillic_to_latin,
    latin_to_cyrillic,
    lower,
    slugify,
    upper,
)

latin_text = st.text(alphabet=sorted(LATIN_TO_CYRILLIC) + list(" ,.-!?0123456789"))
any_text = st.text(max_size=60)


@given(latin_text)
def test_latin_cyrillic_round_trip(text):
    assert cyrillic_to_latin(latin_to_cyrillic(text)) == text


@given(latin_text)
def test_transliteration_preserves_length(text):
    assert len(latin_to_cyrillic(text)) == len(text)


@given(any_text)
def test_slugify_output_charset_and_idempotence(text):
    slug = slugify(text)
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*|", slug)
    assert slugify(slug) == slug


@given(latin_text)
def test_case_conversion_idempotent(text):
    assert upper(upper(text)) == upper(text)
    assert lower(lower(text)) == lower(text)


@given(st.integers(min_value=0, max_value=10**15 - 1))
def test_words_to_amount_round_trip(n):
    from az_text import amount_to_words, words_to_amount

    assert words_to_amount(amount_to_words(n)) == n
