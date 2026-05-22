from include.utils.logger import get_logger

logger = get_logger(__name__)

def validate_crypto_data(df):

    logger.info("Starting crypto data validation")

    # =========================
    # 1. Remove NULL values
    # =========================
    initial_rows = len(df)

    df = df.dropna()

    logger.info(
        f"Removed NULL rows: {initial_rows - len(df)}"
    )

    # =========================
    # 2. Remove duplicate symbol
    # =========================
    before_duplicates = len(df)

    df = df.drop_duplicates(subset=["symbol"])

    logger.info(
        f"Removed duplicate rows: {before_duplicates - len(df)}"
    )

    # =========================
    # 3. Validate positive price
    # =========================
    before_price_filter = len(df)

    df = df[df["price_usd"] > 0]

    logger.info(
        f"Invalid price rows removed: "
        f"{before_price_filter - len(df)}"
    )

    # =========================
    # 4. Validate positive market cap
    # =========================
    before_marketcap_filter = len(df)

    df = df[df["market_cap"] > 0]

    logger.info(
        f"Invalid market cap rows removed: "
        f"{before_marketcap_filter - len(df)}"
    )

    # =========================
    # 5. Validate positive volume
    # =========================
    before_volume_filter = len(df)

    df = df[df["volume"] > 0]

    logger.info(
        f"Invalid volume rows removed: "
        f"{before_volume_filter - len(df)}"
    )

    # =========================
    # 6. Lowercase symbol consistency
    # =========================
    df["symbol"] = df["symbol"].str.lower()

    logger.info("Converted symbol to lowercase")

    # =========================
    # 7. Final validation check
    # =========================
    if df.empty:

        logger.error("Validation failed: dataframe is empty")

        raise ValueError(
            "No valid crypto data after validation"
        )

    logger.info(
        f"Validation success. Final rows: {len(df)}"
    )

    return df