import os


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./store.db")

S3_BUCKET = os.getenv("S3_BUCKET_NAME", "")
S3_ENDPOINT = os.getenv("S3_ENDPOINT_URL")  
AWS_REGION = os.getenv("AWS_REGION", "eu-central-1")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

SECURITY_SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-hillel-key-2026-very-long-secret-string")