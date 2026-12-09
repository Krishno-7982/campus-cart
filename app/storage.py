import io
import os
import uuid

import cloudinary
import cloudinary.uploader
from fastapi import HTTPException, UploadFile, status

from app.config import settings

UPLOAD_DIR = "uploads"
ALLOWED_TYPES = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}
MAX_SIZE = 5 * 1024 * 1024

USE_CLOUDINARY = bool(settings.CLOUDINARY_CLOUD_NAME)

if USE_CLOUDINARY:
    cloudinary.config(
        cloud_name=settings.CLOUDINARY_CLOUD_NAME,
        api_key=settings.CLOUDINARY_API_KEY,
        api_secret=settings.CLOUDINARY_API_SECRET,
        secure=True,
    )


def save_image(file: UploadFile) -> str:
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only JPEG, PNG or WebP images are allowed.",
        )

    data = file.file.read()
    if len(data) > MAX_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Image must be under 5 MB.",
        )

    if USE_CLOUDINARY:
        try:
            result = cloudinary.uploader.upload(
                io.BytesIO(data),
                folder="campus_cart",
                resource_type="image",
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Image upload failed. Please try again.",
            )
        return result["secure_url"]

    filename = uuid.uuid4().hex + ALLOWED_TYPES[file.content_type]
    path = os.path.join(UPLOAD_DIR, filename)

    with open(path, "wb") as f:
        f.write(data)

    return f"/uploads/{filename}"