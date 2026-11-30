
from apitings import transform_posts, validate_transformed_posts


def test_transform_posts_valid_records():
    posts = [
    {"userId": 7, "id": 101, "title": "First post"},
    {"userId": 8, "id": 202, "title": "Second post"}
            ]

    transformed_posts, quarantined_posts = transform_posts(posts)

    assert len(transformed_posts) == 2
    assert len(quarantined_posts) == 0

    assert transformed_posts[0] == {
    "post_id": 101,
    "user_id": 7,
    "title": "First post"
      }
def test_transform_posts_quarantines_missing_title():
    posts = [
        {"userId": 1, "id": 1, "title": "Valid post"},
        {"userId": 2, "id": 2}
    ]

    transformed_posts, quarantined_posts = transform_posts(posts)

    assert len(transformed_posts) == 1
    assert len(quarantined_posts) == 1

    assert quarantined_posts[0]["reason"] == "Missing title"
    assert quarantined_posts[0]["record"] == {"userId": 2, "id": 2}
def test_transform_posts_quarantines_empty_title():
    posts = [
        {"userId": 1, "id": 1, "title": ""}
    ]

    transformed_posts, quarantined_posts = transform_posts(posts)

    assert len(transformed_posts) == 0
    assert len(quarantined_posts) == 1

    assert quarantined_posts[0]["reason"] == "Empty title"

def test_transform_posts_quarantines_null_title():
    posts = [
        {"userId": 1, "id": 1, "title": None}
    ]

    transformed_posts, quarantined_posts = transform_posts(posts)

    assert len(transformed_posts) == 0
    assert len(quarantined_posts) == 1

    assert quarantined_posts[0]["reason"] == "Empty title"

def test_transform_posts_quarantines_missing_user_id():
    posts = [
        {"id": 1, "title": "Post"}
    ]

    transformed_posts, quarantined_posts = transform_posts(posts)

    assert len(transformed_posts) == 0
    assert len(quarantined_posts) == 1
    assert quarantined_posts[0]["reason"] == "Missing userID"


def test_transform_posts_quarantines_missing_post_id():
    posts = [
        {"userId": 1, "title": "Post"}
    ]

    transformed_posts, quarantined_posts = transform_posts(posts)

    assert len(transformed_posts) == 0
    assert len(quarantined_posts) == 1
    assert quarantined_posts[0]["reason"] == "Missing postID"

def test_validate_transformed_posts_raises_when_empty():
    import pytest

    with pytest.raises(ValueError, match="No valid posts to load"):
        validate_transformed_posts([])