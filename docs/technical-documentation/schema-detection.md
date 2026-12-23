
# Dynamic Schema Detection

## Objective
Automatically inspect uploaded datasets regardless of their column count or names.

## Implemented Features

1. Dynamic column identification.
2. Data type detection.
3. Date detection.
4. Numeric values stored as text detection.
5. Mixed-value identification.
6. Missing-value counting.
7. Missing-value percentage calculation.
8. Unique-value counting.
9. Column-level quality status.
10. Duplicate-column detection.
11. Empty-column detection.

## Quality Status

| Status | Meaning |
|---|---|
| Valid | No detected issue under current rules |
| Needs Review | Mixed values detected |
| Contains Missing Values | Missing records found |

## Current Limitations

- Date detection uses an 80% recognition threshold.
- Numeric detection uses an 80% recognition threshold.
- Semantic understanding of unknown columns is not implemented.
- Duplicate columns are detected but not automatically resolved.
- Empty columns are detected but not automatically removed.

## Next Development Stage

- Dynamic data ingestion.
- Country-specific date and number format handling.
- Improved schema mapping.
- Automated preprocessing.
