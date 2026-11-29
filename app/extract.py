import httpx

from app.logger import get_logger

logger = get_logger(__name__)


def fetch_posts(api_url: str, timeout: float = 15.0) -> list[dict]:
    logger.info("fetching data", extra={"api_url": api_url})
    with httpx.Client(timeout=timeout) as client:
        response = client.get(api_url)
        response.raise_for_status()
        data = response.json()
    logger.info("fetch complete", extra={"count": len(data)})
    return data