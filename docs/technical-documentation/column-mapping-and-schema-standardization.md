
# Column Mapping and Schema Standardization

## 1. Overview

The AI-Powered Retail Business Intelligence & Decision-Support Platform supports datasets from different companies, countries and business environments.

Different organizations may use different column names to represent the same business information.

For example:

- Order ID
- Invoice Number
- Transaction ID

All three may represent the same business concept.

The Column Mapping and Schema Standardization module identifies these variations and maps them into a predefined Canonical Retail Schema.

The system also supports unknown columns, duplicate mappings, confidence scoring and conflict resolution.

## 2. Objectives

The objectives of this module are:

- Standardize different column naming conventions.
- Support datasets from multiple companies and countries.
- Map uploaded columns to canonical retail fields.
- Identify unknown and additional columns.
- Calculate rule-based mapping confidence scores.
- Detect duplicate and conflicting mappings.
- Resolve identical and complementary values safely.
- Preserve original uploaded data.
- Provide mapping information for downstream ETL and database processing.

## 3. Architecture

The column mapping workflow follows this sequence:

1. Receive uploaded dataset.
2. Normalize column names.
3. Identify matching aliases.
4. Map recognized columns to canonical fields.
5. Calculate mapping confidence scores.
6. Identify unknown columns.
7. Detect duplicate mappings.
8. Compare values across conflicting columns.
9. Automatically resolve safe cases.
10. Flag conflicting values for manual review.
11. Preserve original uploaded data.

## 4. Canonical Retail Schema

The platform currently defines 15 standard retail fields.

| Canonical Field | Data Type | Description |
|---|---|---|
| invoice_id | string | Invoice or transaction identifier |
| invoice_date | datetime | Transaction date and time |
| customer_id | string | Customer identifier |
| product_id | string | Product identifier |
| product_description | string | Product name or description |
| quantity | integer | Number of units sold |
| unit_price | decimal | Price per unit |
| total_amount | decimal | Total transaction amount |
| country | string | Transaction country |
| region | string | State, city or sales region |
| currency | string | Transaction currency |
| discount | decimal | Discount amount |
| tax | decimal | Tax amount |
| payment_method | string | Payment method |
| order_status | string | Order status |

Each field includes metadata:

- data_type
- description
- required
- nullable
- is_identifier
- mapping_allowed

The canonical schema is maintained in:

`data-engineering/schema_detection/canonical_schema.py`

## 5. Column Alias Mapping

The system uses a predefined alias dictionary to recognize different column names.

Examples:

| Uploaded Column | Canonical Field |
|---|---|
| Order ID | invoice_id |
| Invoice Number | invoice_id |
| Transaction ID | invoice_id |
| Product Name | product_description |
| Item Name | product_description |
| Units Sold | quantity |
| Selling Price | unit_price |
| Sales Amount | total_amount |
| Customer ID | customer_id |
| Payment Mode | payment_method |

The mapping dictionary is maintained in:

`data-engineering/schema_detection/column_mapper.py`

## 6. Column Name Normalization

Column names are normalized before matching.

The normalization process:

- Removes leading and trailing spaces.
- Converts uppercase characters to lowercase.
- Handles camelCase and PascalCase.
- Replaces underscores and hyphens.
- Handles dots and special characters.
- Removes unnecessary spaces.

Examples:

| Original Name | Normalized Name |
|---|---|
| Order_ID | order id |
| Order-ID | order id |
| Order ID | order id |
| order.id | order id |
| customerId | customer id |
| InvoiceDate | invoice date |

This improves matching consistency across different datasets.

## 7. Confidence-Based Mapping

The system provides rule-based confidence scores.

| Match Type | Confidence |
|---|---:|
| Exact alias match | 100% |
| Normalized alias match | 95% |

Mapping statuses are assigned based on confidence:

- High Confidence: 95% or above
- Needs Review: 80% to below 95%
- Low Confidence: below 80%

These scores represent rule-based matching strength, not statistically calibrated probabilities.

The confidence-based function returns:

- Canonical field
- Confidence score
- Mapping status
- Match type
- Explanation

Function:

`map_columns_with_confidence(df)`

## 8. Unknown and Additional Column Handling

Not every company uses the same business fields.

For example:

- Sales Channel
- Warehouse ID
- Delivery Partner
- Loyalty Points

The system identifies columns that do not match the predefined aliases.

The original DataFrame remains unchanged.

Function:

`analyze_column_mapping(df)`

The output contains:

- mapped_columns
- unmapped_columns
- original_columns

Unknown columns are retained for future custom-field registration and mapping review.

## 9. Duplicate Mapping Detection

Multiple uploaded columns may map to the same canonical field.

Example:

| Uploaded Column | Canonical Field |
|---|---|
| Order ID | invoice_id |
| Invoice Number | invoice_id |
| Quantity | quantity |
| Units Sold | quantity |

The system identifies these cases as mapping conflicts.

Function:

`detect_mapping_conflicts(df)`

It groups uploaded columns by their canonical field and reports fields with multiple matching columns.

## 10. Conflict Resolution

The system compares values across columns that map to the same canonical field.

Three resolution outcomes are supported.

### 10.1 Identical Values

When all source columns contain identical values, the system automatically selects the common values.

### 10.2 Complementary Values

When one column contains missing values and another contains corresponding non-missing values, the system combines the available values without overwriting existing non-missing values.

### 10.3 Conflicting Values

When two columns contain different non-missing values for the same record, the system flags the canonical field for manual review.

Function:

`resolve_mapping_conflicts(df)`

The function returns:

- resolved_fields
- resolution_report

Original uploaded columns are preserved.

The current implementation uses exact value comparisons and does not perform fuzzy matching or automatic winner selection.

## 11. Testing and Validation

The following tests were implemented:

| Test File | Purpose |
|---|---|
| test_canonical_schema.py | Canonical schema and metadata |
| test_column_mapper.py | Alias mapping |
| test_column_normalization.py | Column normalization |
| test_mapping_confidence.py | Confidence scoring |
| test_unknown_columns.py | Unknown-column handling |
| test_mapping_conflicts.py | Duplicate mapping detection |
| test_conflict_resolution.py | Conflict resolution |
| test_integrated_column_mapping.py | Integrated functionality |

All eight integrated checks passed.

The integrated test verifies:

1. Column normalization.
2. Basic alias mapping.
3. Confidence mapping.
4. Unknown-column handling.
5. Conflict detection.
6. Conflict resolution.
7. Original data preservation.
8. Backward compatibility.

## 12. Current Limitations

The current implementation has the following limitations:

- Alias mapping uses predefined rules.
- Confidence scores are rule-based.
- Unmapped columns require further review or custom-field registration.
- Conflict resolution uses exact value comparisons.
- Data-type compatibility checks during conflict resolution are not yet implemented.
- Fuzzy matching and AI-assisted semantic mapping are future enhancements.
- The module currently focuses on retail transaction datasets.

## 13. Future Enhancements

Potential improvements include:

- AI-assisted schema and semantic mapping.
- Dynamic custom-field registration.
- Data-type compatibility validation.
- Country-specific date, currency and number handling.
- Mapping review and approval workflow.
- Mapping history and audit trails.
- Configurable company-specific canonical schemas.
- PostgreSQL integration for mapping metadata.

## 14. Conclusion

The Column Mapping and Schema Standardization module provides a flexible foundation for processing datasets from different retail organizations.

It standardizes recognized fields, preserves additional company-specific information, identifies duplicate mappings and safely handles conflicting values.

This module prepares structured data for subsequent preprocessing, ETL, PostgreSQL storage and downstream retail intelligence components.
