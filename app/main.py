import time

from app.clean import clean_posts
from app.config import settings
from app.extract import fetch_posts
from app.load import get_engine, load_posts
from app.logger import get_logger
from app.validate import great_expectations_check, validate_posts

logger = get_logger(__name__)


def run_pipeline() -> dict:
    started = time.perf_counter()
    logger.info("pipeline started")

    raw = fetch_posts(settings.api_url)

    valid, invalid = validate_posts(raw)
    if not great_expectations_check(valid):
        raise RuntimeError("Great Expectations checks failed")

    cleaned = clean_posts(valid)

    engine = get_engine(settings.dsn)
    loaded = load_posts(engine, cleaned)

    duration = round(time.perf_counter() - started, 3)
    summary = {
        "fetched": len(raw),
        "valid": len(valid),
        "invalid": len(invalid),
        "loaded": loaded,
        "duration_sec": duration,
    }
    logger.info("pipeline finished", extra=summary)
    return summary


if __name__ == "__main__":
    run_pipeline()