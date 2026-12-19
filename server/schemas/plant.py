from pydantic import BaseModel, model_validator
from typing import Literal 

class PlantInfo(BaseModel):
    common_name: str
    scientific_name: str
    description: str
    watering: str
    sunlight: str
    soil: str
    temperature: str
    humidity: str
    difficulty: str


class AnalysisResponse(BaseModel):
    status: Literal["identified", "unsupported_plant", "uncertain", "not_a_plant" ]
    plant: PlantInfo | None = None
    message: str | None = None

    @model_validator(mode="after")
    def validate_analysis(self):
        if self.status == "identified" and self.plant is None:
            raise ValueError("Plant information is required when identified")
        elif self.status != "identified" and self.plant is not None:
            raise ValueError("Plant values must not exist")
        
        return self