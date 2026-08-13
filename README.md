# AWS S3 Event-Driven File Mover

A serverless Python application designed to run on AWS Lambda.

## How it Works
1. File uploaded to `amzn-demo-inbound` bucket.
2. S3 triggers `lambda_function.py` via S3 Event Notification.
3. Lambda copies file to `amzn-demo-outbound` and deletes the source object.
