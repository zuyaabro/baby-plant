from fastapi import APIRouter, UploadFile, File,  HTTPException
from schemas.plant import AnalysisResponse
from utils.image_validation import validate_content_type, validate_image_contents, validate_image_size, MAX_FILE_SIZE

router = APIRouter()

@router.post("/api/analyze", response_model=AnalysisResponse)
def analyze_plant(image: UploadFile = File(...)):
    print(f"Image filename {image.filename}")
    print(f"Image Content Type {image.content_type}")
    print(f"Image size {image.size}")

    if not validate_content_type(image.content_type):
        raise HTTPException(
            status_code=415,
            detail="Only JPEG, PNG and WebP images are supported"
        )
        
    image_bytes = image.file.read(MAX_FILE_SIZE + 1)
    if len(image_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image must not exceed 5MiB"
        )
    elif len(image_bytes) == 0:
        raise HTTPException(
            status_code=400,
            detail="Image file is empty"
        )
         
    print(len(image_bytes))

    if not validate_image_contents(image_bytes):
        raise HTTPException(
            status_code=400,
            detail="Invalid, corrupted or unsupported image"
        )
        
    return {
        "status": "uncertain",
        "plant": None,
        "message": "Plant analysis endpoint working", 
    }
    
    
    
