
# Initial Dataset Profiling Report

## Dataset
UCI Online Retail II

## Dataset Structure
- Source format: Excel
- Sheets: Year 2009-2010, Year 2010-2011
- Columns: 8

## Data Quality Findings

| Metric | 2009-2010 | 2010-2011 |
|---|---:|---:|
| Rows | 525461 | 541910 |
| Missing Description | 2928 | 1454 |
| Missing Customer ID | 107927 | 135080 |
| Duplicate Rows | 6865 | 5268 |
| Negative Quantity | 12326 | 10624 |
| Zero Price | 3687 | 2515 |
| Negative Price | 3 | 2 |

## Initial Observations
1. Customer ID contains missing values.
2. Description contains missing values.
3. Duplicate records exist in both sheets.
4. Negative quantities may indicate returns or cancellations.
5. Zero-price transactions require investigation.
6. Negative prices require investigation.
7. United Kingdom is the dominant transaction country.
8. The dataset contains international transactions.

## Preprocessing Considerations
- Investigate duplicate records before removal.
- Preserve transactions with negative quantities for return analysis.
- Investigate zero and negative prices.
- Handle missing customer IDs without blindly deleting records.
- Standardize column names and data types.
- Preserve the original raw dataset.
