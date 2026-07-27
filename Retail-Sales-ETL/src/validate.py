import os
from logger import logger

def validate_data(df):

    logger.info("Validation started")

    print("\n" + "=" * 50)
    print("DATA VALIDATION REPORT")
    print("=" * 50)

    missing = df.isnull().sum()
    duplicate_rows = df.duplicated().sum()
    duplicate_transaction = df["Transaction ID"].duplicated().sum()
    invalid_quantity = (df["Quantity"] <= 0).sum()
    invalid_price = (df["Price per Unit"] <= 0).sum()
    incorrect_total = (
        (df["Quantity"] * df["Price per Unit"]) != df["Total Amount"]
    ).sum()

    print("\n1. Missing Values")
    print(missing)

    print("\n2. Duplicate Rows")
    print(duplicate_rows)

    print("\n3. Duplicate Transaction ID")
    print(duplicate_transaction)

    print("\n4. Invalid Quantity")
    print(invalid_quantity)

    print("\n5. Invalid Price")
    print(invalid_price)

    print("\n6. Incorrect Total Amount")
    print(incorrect_total)

    # =========================
    # Simpan report ke file
    # =========================
    os.makedirs("reports", exist_ok=True)

    report_path = "reports/data_quality_report.txt"

    with open(report_path, "w", encoding="utf-8") as f:

        f.write("DATA QUALITY REPORT\n")
        f.write("=" * 50 + "\n\n")

        f.write(f"Total Rows    : {len(df)}\n")
        f.write(f"Total Columns : {len(df.columns)}\n\n")

        f.write("Missing Values\n")
        f.write(missing.to_string())
        f.write("\n\n")

        f.write(f"Duplicate Rows           : {duplicate_rows}\n")
        f.write(f"Duplicate Transaction ID : {duplicate_transaction}\n")
        f.write(f"Invalid Quantity         : {invalid_quantity}\n")
        f.write(f"Invalid Price            : {invalid_price}\n")
        f.write(f"Incorrect Total Amount   : {incorrect_total}\n")

    logger.info("Validation completed")
    print("\nValidation Complete ✅")
    print("Data Quality Report saved!")