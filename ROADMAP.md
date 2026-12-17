# Roadmap

## Core Features
- [x] Ordinal numbers ("birinci", "iyirmi beşinci") via `ordinal_to_words`
- [x] Currency formatting in words with qəpik via `currency_to_words`
- [x] Latin-to-Cyrillic digraph support (`ts`, `yu`, `ya`, `şç`) via `digraphs=True`
- [x] Alphabet-aware `sort_key` for collation
- [x] Azerbaijani-aware `title` case conversion
- [x] Parse number words back to integers via `words_to_amount`
- [x] Parse ordinals back to integers via `words_to_ordinal`
- [x] Parse currency phrases back to amounts via `words_to_currency`

## Test Coverage
- [x] Edge cases for transliteration, case conversion, slugify and `amount_to_words`
- [x] Round-trip property tests with hypothesis

## Architecture & Refactoring
- [x] Package layout (`az_text/` with submodules) and `pyproject.toml`
- [x] Type hints and a mypy check in CI

## Performance & Polish
- [x] Use `str.translate` tables instead of per-character dict lookups
- [x] GitHub Actions workflow running pytest

## Next
- [ ] Core: `format_phone` helper for Azerbaijani numbers (+994 normalisation)
- [ ] Tests: cover `sort_key` with mixed-case and non-alphabet characters
- [ ] Refactor: share the vowel/suffix tables between `numbers` and a future `suffixes` module
- [ ] Polish: publish `py.typed` check in CI (`mypy --strict` on tests)
