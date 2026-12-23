
import csv
import logging
import sys
from pathlib import Path

INPUT_FILE = Path("practice-data.csv")
OUTPUT_FILE = Path("output.csv")
ERROR_FILE = Path("error.log")

logging.basicConfig(
    filename=ERROR_FILE,
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

REQUIRED_COLUMNS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]


def parse_invoice_csv():
    if not INPUT_FILE.exists():
        print("Error: practice-data.csv not found.")
        return

    valid_rows = []
    error_count = 0

    with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not all(
            column in reader.fieldnames for column in REQUIRED_COLUMNS
        ):
            print("Error: CSV is missing required columns.")
            return

        for line_number, row in enumerate(reader, start=2):
            try:
                invoice_id = row["invoice_id"].strip()
                date = row["date"].strip()
                customer_code = row["customer_code"].strip()
                quantity = int(row["quantity"])
                unit_price = float(row["unit_price"])
                tax_rate = float(row["tax_rate"])

                if not invoice_id or not date or not customer_code:
                    raise ValueError("Required text field is empty")

                if quantity <= 0:
                    raise ValueError("Quantity must be greater than zero")

                if unit_price < 0 or tax_rate < 0:
                    raise ValueError("Price and tax rate cannot be negative")

                valid_rows.append({
                    "invoice_id": invoice_id,
                    "date": date,
                    "customer_code": customer_code,
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "tax_rate": tax_rate
                })

            except (ValueError, TypeError) as error:
                error_count += 1
                logging.error("Line %s: %s | Row: %s", line_number, error, row)

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REQUIRED_COLUMNS)
        writer.writeheader()
        writer.writerows(valid_rows)

    print("Invoice CSV processing completed!")
    print("Valid records:", len(valid_rows))
    print("Invalid records:", error_count)
    print("Output saved to:", OUTPUT_FILE)
    print("Error log saved to:", ERROR_FILE)


if __name__ == "__main__":
    parse_invoice_csv()
