import logging

try:
    import dotenv
except ModuleNotFoundError:  # pragma: no cover - optional dependency
    dotenv = None

if dotenv is not None:  # pragma: no branch - optional dependency
    dotenv.load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

from .mock_slack_client import MockSlackClient

__all__ = ["MockSlackClient"]
