# Universal-S3-API-Interoperability-Latency-Tester
A config-driven Python CLI tool utilizing the boto3 SDK to validate interoperability and benchmark performance across any S3-compatible cloud storage provider. 
By utilizing environment variables to dynamically override the default AWS endpoint URL, this tool executes core CRUD operations (PutObject, GetObject, DeleteObject) and measures network latency to assist with API integration troubleshooting and cross-cloud migrations.
