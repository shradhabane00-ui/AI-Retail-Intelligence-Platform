# Big Data Source Integration

## 1. Objective

Enable the Retail Intelligence Platform to ingest large datasets from distributed storage and big data processing platforms.

## 2. Supported Technologies

| Technology | Purpose | Integration Approach |
|---|---|---|
| Hadoop HDFS | Distributed file storage | HDFS client connector |
| Apache Hive | Querying structured data in Hadoop | Hive SQL connection |
| Apache Spark | Distributed data processing | PySpark integration |

## 3. Integration Architecture

Hadoop HDFS / Hive / Spark
→ Big Data Connectors
→ Unified Ingestion Layer
→ Schema Detection and Profiling
→ Preprocessing and Validation
→ PostgreSQL Staging and Core Storage

## 4. Technology Approach

### Hadoop HDFS
Use an HDFS-compatible Python client to access distributed files.

### Apache Hive
Use a Hive-compatible database connection to execute queries and retrieve structured data.

### Apache Spark
Use PySpark to read and process large datasets that may be too large for ordinary in-memory Pandas processing.

## 5. Design Considerations

- Support large datasets.
- Avoid loading unnecessarily large datasets entirely into memory.
- Support batch-based ingestion.
- Preserve source metadata.
- Handle connection failures.
- Validate schemas before loading data into PostgreSQL.

## 6. Implementation Status

Integration approach documented.

HDFS, Hive and Spark connectors are not yet implemented or tested.