from textkit import slugify, truncate

def test_slugify_no_leading_trailing_hyphens_regression():
    assert slugify('  !Fix!  ') == 'fix'

def test_truncate_does_not_exceed_limit_regression():
    # With limit = 6, should return 3 chars and '...'
    out = truncate('abcdefghi', 6)
    assert out == 'abc...'
    assert len(out) <= 6
