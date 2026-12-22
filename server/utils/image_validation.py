from PIL import Image, UnidentifiedImageError
from io import BytesIO

MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_IMAGE_PIXELS = 20_000_000

ALLOWED_CONTENT_TYPES = ["image/jpeg", "image/png", "image/webp"]
ALLOWED_IMAGE_FORMATS = ["JPEG", "PNG", "WEBP"]

def validate_content_type(content_type: str | None ) -> bool:
    return content_type in ALLOWED_CONTENT_TYPES

def validate_image_size(image_size: int) -> bool:
    return image_size > 0 and image_size <= MAX_FILE_SIZE

def validate_image_contents(image_bytes: bytes) -> bool: #verify the integrity of the file 
    try:
        with Image.open(BytesIO(image_bytes)) as img:
            if img.format not in ALLOWED_IMAGE_FORMATS:
                return False
            if img.width * img.height > MAX_IMAGE_PIXELS:
                return False
            img.verify()
        with Image.open(BytesIO(image_bytes)) as img:
            img.load()
        return True
    except (UnidentifiedImageError, OSError, SyntaxError, Image.DecompressionBombError):
        return False