from extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_to_postgres

FILE_PATH = "data/raw/retail_sales_dataset.csv"

df = extract_data(FILE_PATH)

validate_data(df)

df = transform_data(df)

load_to_postgres(df)