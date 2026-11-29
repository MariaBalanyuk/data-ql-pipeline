from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from app.logger import get_logger
from app.models import CleanPost

logger = get_logger(__name__)

INSERT_SQL = text(
    """
    INSERT INTO posts (id, user_id, title, body, title_length)
    VALUES (:id, :user_id, :title, :body, :title_length)
    ON CONFLICT (id) DO UPDATE
    SET user_id = EXCLUDED.user_id,
        title = EXCLUDED.title,
        body = EXCLUDED.body,
        title_length = EXCLUDED.title_length,
        ingested_at = NOW();
    """
)


def get_engine(dsn: str) -> Engine:
    return create_engine(dsn, pool_pre_ping=True)


def load_posts(engine: Engine, posts: list[CleanPost]) -> int:
    if not posts:
        logger.info("nothing to load")
        return 0

    rows = [p.model_dump() for p in posts]
    with engine.begin() as conn:
        conn.execute(INSERT_SQL, rows)

    logger.info("load finished", extra={"inserted_or_updated": len(rows)})
    return len(rows)