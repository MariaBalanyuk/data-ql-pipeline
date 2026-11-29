from app.models import CleanPost, Post
from app.logger import get_logger

logger = get_logger(__name__)


def clean_title(title: str) -> str:
    return " ".join(title.strip().split())


def clean_body(body: str) -> str:
    return " ".join(body.strip().split())


def clean_posts(posts: list[Post]) -> list[CleanPost]:
    cleaned: list[CleanPost] = []
    for p in posts:
        title = clean_title(p.title)
        body = clean_body(p.body)
        cleaned.append(
            CleanPost(
                id=p.id,
                user_id=p.userId,
                title=title,
                body=body,
                title_length=len(title),
            )
        )
    logger.info("cleaning finished", extra={"count": len(cleaned)})
    return cleaned