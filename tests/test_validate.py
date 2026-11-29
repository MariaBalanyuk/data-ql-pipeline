from app.models import Post
from app.validate import great_expectations_check, validate_posts


def test_validate_splits_valid_and_invalid():
    raw = [
        {"id": 1, "userId": 1, "title": "a", "body": "b"},
        {"id": -1, "userId": 1, "title": "a", "body": "b"},
    ]
    valid, invalid = validate_posts(raw)
    assert len(valid) == 1
    assert len(invalid) == 1


def test_ge_checks_reject_duplicates():
    posts = [
        Post(id=1, userId=1, title="a", body="b"),
        Post(id=1, userId=2, title="c", body="d"),
    ]
    assert great_expectations_check(posts) is False


def test_ge_checks_pass():
    posts = [Post(id=1, userId=1, title="a", body="b")]
    assert great_expectations_check(posts) is True