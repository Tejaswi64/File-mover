import logging
import urllib.parse
import boto3

# Configure logging for CloudWatch
logger = logging.getLogger()
logger.setLevel(logging.INFO)

s3 = boto3.client('s3')

# Target outbound bucket name
TARGET_BUCKET = 'amzn-demo-outbound'


def lambda_handler(event, context):
    """Triggered by S3 Event Notification when a file is uploaded to amzn-demo-inbound.

    Copies the file to amzn-demo-outbound and deletes the original.
    """
    try:
        # Get source bucket and object key from S3 event
        source_bucket = event['Records'][0]['s3']['bucket']['name']
        key = urllib.parse.unquote_plus(
            event['Records'][0]['s3']['object']['key'], encoding='utf-8'
        )

        logger.info(f'Processing file: {key} from bucket: {source_bucket}')

        # Step 1: Copy file to outbound bucket
        copy_source = {'Bucket': source_bucket, 'Key': key}
        s3.copy_object(CopySource=copy_source, Bucket=TARGET_BUCKET, Key=key)
        logger.info(
            f'Successfully copied {key} from {source_bucket} to {TARGET_BUCKET}'
        )

        # Step 2: Delete file from inbound bucket
        s3.delete_object(Bucket=source_bucket, Key=key)
        logger.info(f'Successfully deleted {key} from {source_bucket}')

        return {
            'statusCode': 200,
            'body': f'File {key} successfully moved to {TARGET_BUCKET}',
        }

    except Exception as e:
        logger.error(f'Error processing object {key} from bucket {source_bucket}: {str(e)}')
        raise e
