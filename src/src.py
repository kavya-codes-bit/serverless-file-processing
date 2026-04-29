import boto3
import urllib.parse
import os
from PIL import Image
import io

s3 = boto3.client('s3')
sns = boto3.client('sns')

DEST_BUCKET = 'kav-file-upload-processed'
SNS_TOPIC_ARN = 'arn:aws:sns:ap-south-1:YOUR_ACCOUNT_ID:file-processed-alerts'

def lambda_handler(event, context):
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    file_key = urllib.parse.unquote_plus(
        event['Records'][0]['s3']['object']['key']
    )

    print(f"Processing file: {file_key} from bucket: {source_bucket}")

    response = s3.get_object(Bucket=source_bucket, Key=file_key)
    file_content = response['Body'].read()

    image = Image.open(io.BytesIO(file_content))
    image.thumbnail((200, 200))

    buffer = io.BytesIO()
    image_format = image.format if image.format else 'JPEG'
    image.save(buffer, format=image_format)
    buffer.seek(0)

    filename = file_key.split('/')[-1]
    dest_key = f'thumbnails/thumb_{filename}'

    s3.put_object(
        Bucket=DEST_BUCKET,
        Key=dest_key,
        Body=buffer,
        ContentType=response['ContentType']
    )

    print(f"Thumbnail saved to: {DEST_BUCKET}/{dest_key}")

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject='✅ File Processed Successfully!',
        Message=f"""
Hello Kav,

Your file has been processed!

Original file  : s3://{source_bucket}/{file_key}
Thumbnail saved: s3://{DEST_BUCKET}/{dest_key}
Thumbnail size : 200x200px

— AWS File Processing Pipeline
        """
    )

    return {
        'statusCode': 200,
        'body': f'Successfully processed {filename}'
    }
