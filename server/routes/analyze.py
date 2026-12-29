from fastapi import APIRouter, UploadFile, File,  HTTPException
from schemas.plant import AnalysisResponse
from utils.image_processing import preprocess_image
from utils.image_validation import validate_content_type, validate_image_contents, MAX_FILE_SIZE
from services.plant_analyzer import analyze_plant_image
from google.genai import errors
from fastapi import Request
from utils.rate_limiter import limiter
from google.genai._interactions_errors import (
    APITimeoutError,
    APIConnectionError,
    APIStatusError
)

router = APIRouter()

@router.post("/api/analyze", response_model=AnalysisResponse)
@limiter.limit("3/minute")
@limiter.limit("15/day")
def analyze_plant(request: Request, image: UploadFile = File(...)):
    print(f"Image Content Type {image.content_type}")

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
        
    try:
        processed_image = preprocess_image(image_bytes)
    except OSError as error:
        print(f"Error with image {error}")
        raise HTTPException(
            status_code=500,
            detail="Image processing failed"
        )
    
    try:
        return analyze_plant_image(processed_image)
    except APITimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Plant analysis timed out. Please try again."
        )
    except APIConnectionError:
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to the AI service. Please try again later."
        )
    
    except ValueError:
        raise HTTPException(
            status_code=502,
            detail="Unable to process the AI response"
        )     
    except (errors.APIError, APIStatusError) as error:
        if isinstance(error, APIStatusError):
            status_code = error.status_code
        else:
            status_code = error.code

        if status_code == 429:
            raise HTTPException(
                status_code=429,
                detail="AI usage limit reached. Please try again later."
            )

        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable."
        )