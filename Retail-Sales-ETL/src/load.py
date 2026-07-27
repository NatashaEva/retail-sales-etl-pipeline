import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from logger import logger

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


def load_to_postgres(df):

    logger.info("Load started")

    engine = create_engine(
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    df.to_sql(
        "sales",
        engine,
        if_exists="replace",
        index=False
    )

    logger.info(f"{len(df)} rows loaded into PostgreSQL")

    print("\n" + "=" * 50)
    print("LOAD SUCCESS")
    print("=" * 50)
    print("Table : sales")
    print(f"Rows Loaded : {len(df)}")