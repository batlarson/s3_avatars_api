import os
from dotenv import load_dotenv

load_dotenv()  # carga el .env

BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "mi-bucket-default")
AWS_REGION = os.getenv("AWS_REGION", "eu-west-1")