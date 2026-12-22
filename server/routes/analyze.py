from fastapi import APIRouter, UploadFile, File
from schemas.plant import AnalysisResponse

router = APIRouter()

@router.post("/api/analyze", response_model=AnalysisResponse)
def analyze_plant(image: UploadFile = File(...)):
    return {
        "status": "uncertain",
        "plant": None,
        "message": "Plant analysis endpoint working", 
    }