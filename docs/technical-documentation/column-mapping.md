
# Automatic Column Mapping

## Objective
Standardize different column names from uploaded retail datasets.

## Implemented Features
1. Case-insensitive column matching.
2. Underscore and hyphen normalization.
3. Alternative business terminology recognition.
4. Standard column naming.
5. Duplicate standard-column mapping protection.

## Mapping Examples

| Uploaded Column | Standard Column |
|---|---|
| Order ID | Invoice |
| Invoice Number | Invoice |
| Product Name | Description |
| Units Sold | Quantity |
| Quantity Sold | Quantity |
| Sales Amount | Price |
| Unit Price | Price |
| Region | Country |
| Customer ID | Customer ID |

## Duplicate Mapping Protection
When multiple uploaded columns map to the same standard column, the first matching column is mapped. Other conflicting columns remain unchanged.

## Current Limitation
The system uses predefined mapping rules. AI-assisted schema recommendations and user confirmation for ambiguous mappings are planned enhancements.
