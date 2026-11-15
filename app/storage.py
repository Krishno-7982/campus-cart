import os
import uuid
from fastapi import HTTPException, UploadFile, status


UPLOAD_DIR = "uploads"
ALLOWED_TYPES = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
}
MAX_SIZE = 5 * 1024 * 1024

def save_image(file: UploadFile) -> str:
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail= "Only JPEG, PNG or WebP images are allowed.",
        )
    
    data = file.file.read()
    if len(data) > MAX_SIZE:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail="Image must be under 5 MB.",
        )
    filename = uuid.uuid4().hex + ALLOWED_TYPES[file.content_type]
    path = os.path.join(UPLOAD_DIR, filename)

    with open(path, "wb") as f:
        f.write(data)

    return f"/uploads/{filename}"
