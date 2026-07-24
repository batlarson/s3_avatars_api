import boto3
from botocore.exceptions import ClientError
from config import BUCKET_NAME

BUCKET_NAME = "mi-bucket-ibon"

s3 = boto3.client('s3')

def generate_upload_url(user_id: str, filename: str) -> str:
    """
    Devuelve una presigned URL para que el frontend
    suba una foto de perfil directamente a S3.
    Válida 10 minutos.
    Guardar en: 'avatars/{user_id}/{filename}'
    """
    return s3.generate_presigned_url(
        ClientMethod='put_object',
        Params={'Bucket': BUCKET_NAME, 'Key': f'avatars/{user_id}/{filename}'},
        ExpiresIn=600,
    )
    

def generate_download_url(user_id: str, filename: str) -> str:
    """
    Devuelve una presigned URL para descargar la foto de perfil.
    Válida 1 hora.
    """
    return s3.generate_presigned_url(
        ClientMethod='get_object',
        Params={'Bucket': BUCKET_NAME, 'Key': f'avatars/{user_id}/{filename}'},
        ExpiresIn=3600,
    )
    

def delete_avatar(user_id: str, filename: str) -> None:
    """
    Borra el avatar del usuario de S3.
    """
    s3.delete_object(
        Bucket=BUCKET_NAME,
        Key=f'avatars/{user_id}/{filename}',
    )
    

def list_user_avatars(user_id: str) -> list[str]:
    """
    Devuelve la lista de keys de todos los avatares
    subidos por un usuario (prefijo 'avatars/{user_id}/').
    """
    response = s3.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix=f'avatars/{user_id}/',
    )
    # Si no hay objetos, 'Contents' no viene en la respuesta
    contents = response.get('Contents', [])
    return [obj['Key'] for obj in contents]
