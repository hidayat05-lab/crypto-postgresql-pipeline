import pandas as pd

from include.validation.crypto_validation import validate_crypto_data
from include.utils.logger import get_logger

logger = get_logger(__name__)

def transform_crypto_data():

    logger.info("Starting transformation process")

    df = pd.read_csv("/tmp/crypto_raw.csv")

    selected_columns = [
        "id",
        "symbol",
        "current_price",
        "market_cap",
        "total_volume"
    ]

    df = df[selected_columns]

    df.columns = [
        "coin_name",
        "symbol",
        "price_usd",
        "market_cap",
        "volume"
    ]

    logger.info("Column selection completed")

    # =========================
    # VALIDATION
    # =========================
    df = validate_crypto_data(df)

    # =========================
    # SAVE TRANSFORMED FILE
    # =========================
    df.to_csv(
        "/tmp/crypto_transformed.csv",
        index=False
    )

    logger.info("Transformation completed successfully")