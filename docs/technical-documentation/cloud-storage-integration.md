# Cloud Storage Integration

## 1. Objective

Enable companies to ingest retail datasets stored in cloud storage platforms.

## 2. Supported Platforms

| Platform | Storage Service | Integration Approach |
|---|---|---|
| AWS | Amazon S3 | Boto3 |
| Microsoft Azure | Azure Data Lake Storage | Azure Storage SDK |
| Google Cloud | Google Cloud Storage | Google Cloud Storage SDK |

## 3. Integration Architecture

Cloud Storage
→ Cloud Connectors
→ Unified Ingestion Layer
→ Schema Detection and Profiling
→ Preprocessing and Validation
→ PostgreSQL Staging and Core Storage

## 4. Connector Responsibilities

- Authenticate securely with the cloud provider.
- Access authorized storage locations.
- Identify available datasets.
- Read supported file formats.
- Transfer data to the unified ingestion layer.
- Capture source metadata and ingestion status.

## 5. Security Considerations

- Use environment variables or secure secret management.
- Never store access keys or passwords in source code.
- Follow least-privilege access.
- Validate access permissions.
- Protect sensitive business data.

## 6. Implementation Status

Cloud integration architecture documented.

AWS S3, Azure Data Lake and Google Cloud Storage connectors are not yet implemented or tested.