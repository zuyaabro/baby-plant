from PIL import Image, ImageOps
from io import BytesIO

MAX_IMAGE_DIMENSION = 1024
JPEG_QUALITY = 85

def preprocess_image(image_bytes: bytes) -> bytes:
    with Image.open(BytesIO(image_bytes)) as img:
        img = ImageOps.exif_transpose(img)
        img.thumbnail((MAX_IMAGE_DIMENSION, MAX_IMAGE_DIMENSION))
        img = img.convert("RGB")
        output = BytesIO() # store binary data
        # no perm image storage, save it to this buffer 
        img.info.clear()
        img.save(output, format="JPEG", quality=JPEG_QUALITY)
        return output.getvalue()
    