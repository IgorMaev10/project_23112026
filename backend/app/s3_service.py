import os
import uuid
import boto3
import config
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import UploadFile


S3_BUCKET = config.S3_BUCKET
S3_ENDPOINT = config.S3_ENDPOINT
AWS_REGION = config.AWS_REGION
AWS_ACCESS_KEY_ID = config.AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY = config.AWS_SECRET_ACCESS_KEY


async def upload_file_to_s3(file: UploadFile) -> str:
    content = await file.read()
    ext = file.filename.split(".")[-1] if file.filename and "." in file.filename else "jpg"
    unique_name = f"products/{uuid.uuid4()}.{ext}"

    if S3_BUCKET:
        try:
            s3_client = boto3.client(
                "s3",
                endpoint_url=S3_ENDPOINT,
                region_name=AWS_REGION,
                aws_access_key_id=AWS_ACCESS_KEY_ID,
                aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
            )
            s3_client.put_object(
                Bucket=S3_BUCKET,
                Key=unique_name,
                Body=content,
                ContentType=file.content_type or "image/jpeg",
            )
            base_url = S3_ENDPOINT.rstrip("/") if S3_ENDPOINT else f"https://{S3_BUCKET}.s3.{AWS_REGION}.amazonaws.com"
            return f"{base_url}/{S3_BUCKET}/{unique_name}" if S3_ENDPOINT else f"{base_url}/{unique_name}"
        except (BotoCoreError, ClientError) as e:
            print(f"S3 error: {e}")

    
    os.makedirs("uploads/products", exist_ok=True)
    local_path = f"uploads/{unique_name}"
    with open(local_path, "wb") as f:
        f.write(content)
    return f"/static/{unique_name}"