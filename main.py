import logging
from etl.extract import extract
from etl.transform import transform
from etl.load import load

logging.basicConfig(filename="etl.log", level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

try:
    logging.info("Extract started")
    orders, items, customers = extract()
    logging.info(f"Extracted: {len(orders)} orders")

    logging.info("Transform started")
    df = transform(orders, items, customers)
    logging.info(f"Transformed: {len(df)} rows")

    logging.info("Load started")
    load(df)
    logging.info("Load finished successfully")
except Exception as e:
    logging.error(f"Pipeline failed: {e}")
    raise 

