from pydantic import ValidationError

from app.logger import get_logger
from app.models import Post

logger = get_logger(__name__)


def validate_posts(raw: list[dict]) -> tuple[list[Post], list[dict]]:
    valid: list[Post] = []
    invalid: list[dict] = []

    for idx, item in enumerate(raw):
        try:
            valid.append(Post.model_validate(item))
        except ValidationError as exc:
            logger.warning(
                "invalid record",
                extra={"index": idx, "errors": exc.errors(), "record": item},
            )
            invalid.append(item)

    logger.info(
        "validation finished",
        extra={"valid": len(valid), "invalid": len(invalid)},
    )
    return valid, invalid


def great_expectations_check(posts: list[Post]) -> bool:
    """Lightweight GE-style checks (no full GE context needed for MVP)."""
    if not posts:
        logger.error("GE check failed: empty dataset")
        return False

    ids = [p.id for p in posts]
    if len(ids) != len(set(ids)):
        logger.error("GE check failed: duplicate ids")
        return False

    for p in posts:
        if p.id <= 0:
            logger.error("GE check failed: non-positive id", extra={"id": p.id})
            return False
        if not p.title or not p.body:
            logger.error("GE check failed: empty title/body", extra={"id": p.id})
            return False

    logger.info("GE checks passed", extra={"count": len(posts)})
    return True