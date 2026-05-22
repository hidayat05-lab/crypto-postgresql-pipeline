import pandas as pd
from datetime import datetime

from include.utils.db import get_engine
from include.utils.logger import get_logger
from include.validation.crypto_validation import validate_crypto_data

logger = get_logger(__name__)


def load_crypto_data():

    try:
        logger.info("Starting load to staging")

        # read transformed data
        df = pd.read_csv("/tmp/crypto_transformed.csv")

        logger.info(f"Rows loaded from CSV: {len(df)}")

        # validation (IMPORTANT FIX)
        df = validate_crypto_data(df)

        logger.info(f"Rows after validation: {len(df)}")

        # add ingestion time
        df["ingestion_time"] = datetime.now()

        # use centralized DB engine
        engine = get_engine()

        logger.info("Loading data to staging table")

        # load to staging
        df.to_sql(
            name="crypto_staging",
            con=engine,
            if_exists="append",
            index=False
        )

        logger.info(f"Successfully loaded {len(df)} rows to crypto_staging")

    except Exception as e:
        logger.error(f"Load staging failed: {str(e)}")
        raise