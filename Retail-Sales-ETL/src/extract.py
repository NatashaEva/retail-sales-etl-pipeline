import pandas as pd
from logger import logger


def extract_data(file_path):
    """
    Membaca dataset CSV.
    """

    logger.info("Extract started")

    df = pd.read_csv(file_path)

    logger.info(f"Extract success ({len(df)} rows)")

    print("=" * 50)
    print("EXTRACT SUCCESS")
    print("=" * 50)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    return df