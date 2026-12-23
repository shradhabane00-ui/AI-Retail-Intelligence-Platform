
# Database Setup

## Database Details
- Database Name: retail_intelligence_db
- DBMS: PostgreSQL 18

## Database Schemas

| Schema | Purpose |
|---|---|
| staging | Stores incoming raw data |
| core | Stores cleaned and standardized data |
| analytics | Stores business intelligence outputs |
| metadata | Stores dataset and pipeline information |

## Table: metadata.data_sources

| Column | Data Type | Description |
|---|---|---|
| source_id | SERIAL PRIMARY KEY | Unique dataset ID |
| source_name | VARCHAR(150) | Dataset name |
| source_type | VARCHAR(50) | Dataset category |
| country | VARCHAR(100) | Source country |
| file_format | VARCHAR(20) | Dataset file format |
| created_at | TIMESTAMP | Record creation time |

## Initial Sample Record

UK Retail Dataset – United Kingdom – CSV
