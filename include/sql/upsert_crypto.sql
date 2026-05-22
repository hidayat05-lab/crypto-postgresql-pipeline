INSERT INTO crypto_market (

    coin_name,
    symbol,
    price_usd,
    market_cap,
    volume,
    ingestion_time

)

SELECT

    coin_name,
    symbol,
    price_usd,
    market_cap,
    volume,
    ingestion_time

FROM crypto_staging;