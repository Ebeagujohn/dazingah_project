import os
from django.core.exceptions import ValidationError

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


def validate_image_file(file_obj):
    if not file_obj:
        return

    ext = os.path.splitext(file_obj.name)[1].lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValidationError(
            "Unsupported image format. Please upload a JPG, JPEG, PNG, or WEBP file."
        )

    if file_obj.size > MAX_IMAGE_SIZE_BYTES:
        raise ValidationError(
            "Image file is too large. Maximum allowed size is 5 MB."
        )