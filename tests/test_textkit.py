from textkit import slugify, truncate


def test_basic_slug():
    assert slugify("Hello World") == "hello-world"

def test_no_leading_or_trailing_hyphens():
    assert slugify("  Hello!  ") == "hello"

def test_collapses_punctuation_runs():
    assert slugify("a -- b") == "a-b"

def test_truncate_short_text_untouched():
    assert truncate("hi", 10) == "hi"

def test_truncate_respects_total_length():
    # Result must never exceed the limit, ellipsis included.
    assert len(truncate("abcdefghij", 8)) <= 8

# Regression tests

def test_slugify_unicode_dash_and_strip():
    # Should handle unicode dashes and trim as well
    assert slugify(" –– Hello — World! –– ") == "hello-world"

def test_truncate_exactly_limit_length():
    # Should never exceed length when adding ellipsis
    assert len(truncate("abcdefghij", 8)) == 8
    assert truncate("abcdefghij", 8) == "abcde..."
    assert truncate("abcdefghij", 3) == "abc"
    assert truncate("abcdefghij", 2) == "ab"
    assert truncate("abcdefghij", 1) == "a"
