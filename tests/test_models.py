import pytest
from pydantic import ValidationError

from app.models import Post


def test_post_valid():
    p = Post(id=1, userId=2, title="hello", body="world")
    assert p.id == 1
    assert p.userId == 2


def test_post_invalid_id():
    with pytest.raises(ValidationError):
        Post(id=0, userId=1, title="t", body="b")


def test_post_empty_title():
    with pytest.raises(ValidationError):
        Post(id=1, userId=1, title="   ", body="b")