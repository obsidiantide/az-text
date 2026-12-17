import pytest
from az_text import cyrillic_to_latin, latin_to_cyrillic, upper, lower, slugify, amount_to_words, ordinal_to_words, currency_to_words, sort_key, title

def test_cyrillic_to_latin():
    assert cyrillic_to_latin("Салам, Нәҹәсән?") == "Salam, Nəcəsən?"
    assert cyrillic_to_latin("Бакы, Ҝәнҹә, Нахчыван, Шәки") == "Bakı, Gəncə, Naxçıvan, Şəki"
    assert cyrillic_to_latin("Ғәләбә") == "Ğələbə"
    assert cyrillic_to_latin("Јазычы") == "Yazıçı"
    assert cyrillic_to_latin("Өмүр вә Үмид") == "Ömür və Ümid"

def test_latin_to_cyrillic():
    assert latin_to_cyrillic("Salam, Nəcəsən?") == "Салам, Нәҹәсән?"
    assert latin_to_cyrillic("Bakı, Gəncə, Naxçıvan, Şəki") == "Бакы, Ҝәнҹә, Нахчыван, Шәки"
    assert latin_to_cyrillic("Ğələbə") == "Ғәләбә"
    assert latin_to_cyrillic("Yazıçı") == "Јазычы"
    assert latin_to_cyrillic("Ömür və Ümid") == "Өмүр вә Үмид"

def test_transliteration_roundtrip():
    phrase = "Bakı, Gəncə, Naxçıvan, Şəki"
    assert cyrillic_to_latin(latin_to_cyrillic(phrase)) == phrase

def test_upper_lower():
    assert upper("Bakı, İsmayıllı") == "BAKI, İSMAYILLI"
    assert lower("BAKI, İSMAYILLI") == "bakı, ismayıllı"

def test_slugify():
    assert slugify("Mənim Gözəl Şəhərim!") == "menim-gozel-seherim"

def test_amount_to_words():
    assert amount_to_words(0) == "sıfır"
    assert amount_to_words(1) == "bir"
    assert amount_to_words(25) == "iyirmi beş"
    assert amount_to_words(100) == "yüz"
    assert amount_to_words(105) == "yüz beş"
    assert amount_to_words(1999) == "min doqquz yüz doxsan doqquz"
    assert amount_to_words(25000) == "iyirmi beş min"
    assert amount_to_words(1000000) == "bir milyon"
    assert amount_to_words(2500000) == "iki milyon beş yüz min"
    assert amount_to_words(1000000000) == "bir milyard"
    assert amount_to_words(3400000000) == "üç milyard dörd yüz milyon"

def test_amount_to_words_rejects_negative():
    with pytest.raises(ValueError):
        amount_to_words(-5)

@pytest.mark.parametrize("value", [1.5, "10", None, True])
def test_amount_to_words_rejects_non_integers(value):
    with pytest.raises(TypeError):
        amount_to_words(value)

def test_amount_to_words_thousand_boundaries():
    assert amount_to_words(1000) == "min"
    assert amount_to_words(2000) == "iki min"
    assert amount_to_words(1001000) == "bir milyon min"
    assert amount_to_words(999999) == "doqquz yüz doxsan doqquz min doqquz yüz doxsan doqquz"

def test_transliteration_keeps_unmapped_characters():
    assert cyrillic_to_latin("123 - Salam!") == "123 - Salam!"
    assert latin_to_cyrillic("") == ""

def test_cyrillic_digraphs():
    assert cyrillic_to_latin("Юсиф") == "Yusif"
    assert cyrillic_to_latin("Яшар") == "Yaşar"
    assert cyrillic_to_latin("ЦЕНТР".title()) == "Tsentr"

def test_upper_lower_dotted_and_dotless_i():
    assert upper("iı") == "İI"
    assert lower("İI") == "iı"
    assert lower(upper("Işıq")) == "ışıq"

def test_slugify_edge_cases():
    assert slugify("") == ""
    assert slugify("  --İstanbul--  IŞIQ  ") == "istanbul-isiq"
    assert slugify("Çay & Şəkər, 2024!") == "cay-seker-2024"
    assert slugify("!!!") == ""


def test_amount_to_words_trillions_and_upper_bound():
    assert amount_to_words(10**12) == "bir trilyon"
    assert amount_to_words(2 * 10**12 + 5) == "iki trilyon beş"
    assert amount_to_words(10**15 - 1).startswith("doqquz yüz doxsan doqquz trilyon")
    with pytest.raises(ValueError):
        amount_to_words(10**15)


@pytest.mark.parametrize("number, expected", [
    (1, "birinci"),
    (2, "ikinci"),
    (3, "üçüncü"),
    (4, "dördüncü"),
    (5, "beşinci"),
    (6, "altıncı"),
    (9, "doqquzuncu"),
    (10, "onuncu"),
    (20, "iyirminci"),
    (25, "iyirmi beşinci"),
    (50, "əllinci"),
    (100, "yüzüncü"),
    (1000, "mininci"),
    (1000000, "bir milyonuncu"),
])
def test_ordinal_to_words(number, expected):
    assert ordinal_to_words(number) == expected


def test_ordinal_to_words_rejects_invalid_input():
    with pytest.raises(ValueError):
        ordinal_to_words(0)
    with pytest.raises(ValueError):
        ordinal_to_words(-3)
    with pytest.raises(TypeError):
        ordinal_to_words("3")


@pytest.mark.parametrize("amount, expected", [
    (0, "sıfır manat"),
    (1, "bir manat"),
    (2.5, "iki manat əlli qəpik"),
    ("12.05", "on iki manat beş qəpik"),
    ("0.99", "doxsan doqquz qəpik"),
    (0.07, "yeddi qəpik"),
    (1000, "min manat"),
    ("1000.01", "min manat bir qəpik"),
])
def test_currency_to_words(amount, expected):
    assert currency_to_words(amount) == expected


def test_currency_to_words_rejects_invalid_input():
    with pytest.raises(ValueError):
        currency_to_words(-1)
    with pytest.raises(ValueError):
        currency_to_words("1.234")
    with pytest.raises(ValueError):
        currency_to_words("abc")
    with pytest.raises(ValueError):
        currency_to_words(float("nan"))
    with pytest.raises(TypeError):
        currency_to_words(None)
    with pytest.raises(TypeError):
        currency_to_words(True)


def test_sort_key_follows_azerbaijani_alphabet():
    words = ["zebra", "şəhər", "sular", "çay", "cay", "ğ", "g", "h", "x", "ı", "i", "ə", "e", "f", "o", "ö", "p"]
    assert sorted(words, key=sort_key) == [
        "cay", "çay", "e", "ə", "f", "g", "ğ", "h", "x", "ı", "i", "o", "ö", "p", "sular", "şəhər", "zebra",
    ]


def test_sort_key_is_case_insensitive_and_handles_dotted_i():
    assert sort_key("Iş") == sort_key("ış")
    assert sort_key("İş") == sort_key("iş")
    assert sorted(["İz", "Ilıq", "Ağac"], key=sort_key) == ["Ağac", "Ilıq", "İz"]


def test_sort_key_puts_non_letters_first_and_prefix_before_longer():
    assert sorted(["a b", "ab", "a1", "a"], key=sort_key) == ["a", "a b", "a1", "ab"]


@pytest.mark.parametrize("latin,expected", [
    ("ts", "ц"),
    ("Ts", "Ц"),
    ("TS", "Ц"),
    ("yu", "ю"),
    ("Yu", "Ю"),
    ("ya", "я"),
    ("Ya", "Я"),
    ("şç", "щ"),
    ("Şç", "Щ"),
    ("yaş", "яш"),
    ("kitab", "китаб"),
])
def test_latin_to_cyrillic_digraphs(latin, expected):
    assert latin_to_cyrillic(latin, digraphs=True) == expected


def test_latin_to_cyrillic_digraphs_are_opt_in():
    assert latin_to_cyrillic("ya") == "ја"
    assert latin_to_cyrillic("ts") == "тс"


def test_digraph_roundtrip_from_cyrillic():
    for word in ["цирк", "юмор", "яз", "Щука", "Ялан"]:
        assert latin_to_cyrillic(cyrillic_to_latin(word), digraphs=True) == word


def test_title_azerbaijani_dotted_and_dotless_i():
    assert title("iLHAM əliyev") == "İlham Əliyev"
    assert title("ışıq İSTANBUL") == "Işıq İstanbul"


def test_title_keeps_punctuation_digits_and_spacing():
    assert title("bakı-2024,  gəncə!") == "Bakı-2024,  Gəncə!"
    assert title("") == ""


import pytest
from az_text import words_to_amount


@pytest.mark.parametrize("words, expected", [
    ("sıfır", 0),
    ("bir", 1),
    ("on beş", 15),
    ("yüz", 100),
    ("yüz iyirmi üç", 123),
    ("iki yüz", 200),
    ("min", 1000),
    ("iki min üç yüz", 2300),
    ("bir milyon", 1000000),
    ("bir milyon min", 1001000),
    ("doqquz yüz doxsan doqquz trilyon", 999 * 10**12),
    ("  İyirmi   BEŞ ", 25),
])
def test_words_to_amount(words, expected):
    assert words_to_amount(words) == expected


@pytest.mark.parametrize("words", [
    "", "   ", "salam", "beş iyirmi", "min milyon", "iyirmi yüz", "milyon",
    "bir bir", "on on", "yüz yüz",
])
def test_words_to_amount_rejects_invalid(words):
    with pytest.raises(ValueError):
        words_to_amount(words)


def test_words_to_amount_rejects_non_string():
    with pytest.raises(TypeError):
        words_to_amount(5)  # type: ignore[arg-type]


from az_text import words_to_ordinal


@pytest.mark.parametrize("number", [1, 2, 3, 4, 9, 10, 11, 20, 25, 40, 99, 100, 101, 1000, 2024, 1000000])
def test_words_to_ordinal_round_trip(number):
    assert words_to_ordinal(ordinal_to_words(number)) == number


def test_words_to_ordinal_known_values_and_case():
    assert words_to_ordinal("iyirmi beşinci") == 25
    assert words_to_ordinal("  Birinci ") == 1


@pytest.mark.parametrize("bad", ["", "   ", "beş", "birinc", "sıfırıncı", "beşinci iyirmi", "xyzinci"])
def test_words_to_ordinal_rejects_invalid_input(bad):
    with pytest.raises(ValueError):
        words_to_ordinal(bad)


def test_words_to_ordinal_rejects_non_string():
    with pytest.raises(TypeError):
        words_to_ordinal(5)


def test_words_to_currency_examples():
    from decimal import Decimal
    from az_text import words_to_currency

    assert words_to_currency("iki manat əlli qəpik") == Decimal("2.50")
    assert words_to_currency("bir manat") == Decimal("1")
    assert words_to_currency("on qəpik") == Decimal("0.10")
    assert words_to_currency("sıfır manat") == Decimal("0")


def test_words_to_currency_round_trip():
    from decimal import Decimal
    from az_text import currency_to_words, words_to_currency

    for value in ["0", "0.01", "0.99", "1", "12.34", "100.05", "1000000.99"]:
        assert words_to_currency(currency_to_words(value)) == Decimal(value)


def test_words_to_currency_rejects_invalid():
    import pytest
    from az_text import words_to_currency

    for bad in ["", "manat", "qəpik", "iki", "iki qəpik manat", "bir manat yüz qəpik",
                "iki manat manat", "iki manat əlli qəpik üç"]:
        with pytest.raises(ValueError):
            words_to_currency(bad)
    with pytest.raises(TypeError):
        words_to_currency(5)  # type: ignore[arg-type]


def test_words_round_trip_over_every_number_up_to_2000():
    for n in range(0, 2001):
        assert words_to_amount(amount_to_words(n)) == n
        if n >= 1:
            assert words_to_ordinal(ordinal_to_words(n)) == n


@pytest.mark.parametrize("n", [10**3 - 1, 10**6 - 1, 10**9 - 1, 10**12 - 1, 10**15 - 1])
def test_words_round_trip_at_scale_boundaries(n):
    assert words_to_amount(amount_to_words(n)) == n
    assert words_to_ordinal(ordinal_to_words(n)) == n
