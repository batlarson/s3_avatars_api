# S3 Avatars API

FastAPI service for managing user avatar uploads and downloads using AWS S3 presigned URLs.

## Overview

This API allows clients (e.g. a frontend) to upload and retrieve user avatars directly to/from AWS S3 without routing large files through the backend. The API generates short-lived presigned URLs that the client uses to interact with S3 directly.

## Tech stack

- Python 3.11+
- FastAPI
- boto3 (AWS SDK for Python)
- Pydantic
- python-dotenv

## Project structure

avatares_api/
├── main.py # FastAPI app and endpoints
├── s3_service.py # S3 integration logic
├── config.py # Environment configuration
├── .env.example # Example environment variables
├── requirements.txt # Python dependencies
└── README.

## Setup

1. Clone the repository:
```bash
   git clone https://github.com/batlarson/s3_avatars_api.git
   cd s3_avatars_api
```

2. Create a virtual environment and install dependencies:
```bash
   python -m venv venv
   source venv/bin/activate   # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
```

3. Copy the environment template and fill in your values:
```bash
   cp .env.example .env
```

   Required variables:
   - `S3_BUCKET_NAME`: name of your S3 bucket
   - `AWS_REGION`: AWS region where the bucket lives (e.g. `eu-west-1`)

4. Make sure your AWS credentials are configured (`aws configure` or environment variables).

## Running the API

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive docs: `http://localhost:8000/docs`.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/users/{user_id}/avatar/upload-url` | Get a presigned URL to upload an avatar |
| GET | `/users/{user_id}/avatar/download-url` | Get a presigned URL to download an avatar |
| GET | `/users/{user_id}/avatars` | List all avatars for a user |
| DELETE | `/users/{user_id}/avatar/{filename}` | Delete an avatar |

## Notes

- Upload URLs expire after 10 minutes.
- Download URLs expire after 1 hour.
- Avatars are stored under the key prefix `avatars/{user_id}/`.