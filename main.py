from fastapi import FastAPI
from pydantic import BaseModel

from s3_service import (
    generate_upload_url,
    generate_download_url,
    delete_avatar,
    list_user_avatars,
)

app = FastAPI()

class PresignedURLResponse(BaseModel):
    url: str
    expires_in: int


class AvatarListResponse(BaseModel):
    user_id: str
    avatars: list[str]


@app.post("/users/{user_id}/avatar/upload-url", response_model=PresignedURLResponse)
def get_upload_url(user_id: str, filename: str) -> PresignedURLResponse:
    """
    Genera una presigned URL para que el frontend suba un avatar
    directamente a S3, sin pasar por el backend.
    """
    url = generate_upload_url(user_id=user_id, filename=filename)
    return PresignedURLResponse(url=url, expires_in=600)


@app.get("/users/{user_id}/avatar/download-url", response_model=PresignedURLResponse)
def get_download_url(user_id: str, filename: str) -> PresignedURLResponse:
    url = generate_download_url(user_id=user_id, filename=filename)
    return PresignedURLResponse(url=url, expires_in=3600)


@app.delete("/users/{user_id}/avatar/{filename}", status_code=204)
def remove_avatar(user_id: str, filename: str) -> None:
    delete_avatar(user_id=user_id, filename=filename)
    

@app.get("/users/{user_id}/avatars", response_model=AvatarListResponse)
def list_avatars(user_id: str) -> AvatarListResponse:
    avatars = list_user_avatars(user_id=user_id)
    return AvatarListResponse(user_id=user_id, avatars=avatars)