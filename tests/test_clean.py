from app.clean import clean_posts, clean_title
from app.models import Post


def test_clean_title_collapses_whitespace():
    assert clean_title("  hello   world  ") == "hello world"


def test_clean_posts_maps_fields():
    posts = [Post(id=1, userId=7, title="  hi  ", body=" there ")]
    cleaned = clean_posts(posts)
    assert cleaned[0].user_id == 7
    assert cleaned[0].title == "hi"
    assert cleaned[0].title_length == 2