from sqlalchemy import text
from include.utils.db import get_engine
from include.utils.logger import get_logger

logger = get_logger(__name__)


def load_final_upsert():

    try:
        logger.info("Starting final load")

        engine = get_engine()

        # baca file SQL
        with open("include/sql/upsert_crypto.sql", "r") as file:
            query = file.read()

        with engine.begin() as conn:
            conn.execute(text(query))

        logger.info("Final load success")

    except Exception as e:
        logger.error(f"Final load failed: {e}")
        raise