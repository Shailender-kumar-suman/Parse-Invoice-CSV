# Parse Invoice CSV

## Project Overview
A Python-based project that reads invoice CSV files, validates records, separates valid records, and logs malformed records.

## Technologies Used
- Python 3
- CSV Module
- Logging Module
- pathlib Module

## Input File
`practice-data.csv`

The CSV contains the following fields:
- invoice_id
- date
- customer_code
- quantity
- unit_price
- tax_rate

## Validation Rules
- Required text fields must not be empty.
- Quantity must be greater than zero.
- Unit price cannot be negative.
- Tax rate cannot be negative.
- Numeric fields must contain valid numbers.

## Output Files
- `output.csv` – Stores valid invoice records.
- `error.log` – Stores details of invalid records.

## Execution

Run the following command:

```bash
python invoice_parser.py
```

## Current Execution Result
- Total valid records: 160
- Invalid records: 0
- Processing completed successfully.

## Assumptions and Limitations
- Input CSV must contain all six required columns.
- Quantity must be an integer.
- Unit price and tax rate must be numeric.
- Date values are read as text and are not checked for date format.
- The program processes a local CSV file.

## Testing
The normal input test was completed successfully with 160 valid records and 0 invalid records.

Additional tests to perform:
1. Missing input file.
2. Invalid quantity or negative price.
3. Empty required field.

## Author
Shailender Kumar Suman
