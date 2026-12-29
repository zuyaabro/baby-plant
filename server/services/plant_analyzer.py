import os
from google import genai
from schemas.plant import AnalysisResponse
import base64
from google.genai import types

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

if not GEMINI_API_KEY or not GEMINI_MODEL:
    raise RuntimeError("Missing Gemini configuration")

GEMINI_TIMEOUT_MS = 90_000

client = genai.Client(
    api_key=GEMINI_API_KEY,
    http_options=types.HttpOptions(timeout=GEMINI_TIMEOUT_MS)
)

PLANT_ANALYSIS_PROMPT = """
You are an indoor houseplant identification expert.

Analyze the provided image, identify the plant, and provide
accurate and practical care instructions.

Only support plants commonly grown indoors as houseplants.

Return one of the following statuses:

- identified: The plant is confidently identified as a supported houseplant.
- unsupported_plant: The plant is identified but is not commonly grown indoors.
- uncertain: The image is unclear or the plant cannot be confidently identified.
- not_a_plant: No actual plant is present in the image.

Do not guess or invent plant information. If you are unsure,
return the uncertain status and ask for a clearer photograph.

If the status is identified, provide the following plant information:
- Common name
- Scientific name
- Description
- Watering requirements
- Sunlight requirements
- Soil requirements
- Temperature requirements
- Humidity requirements
- Care difficulty

Keep descriptions concise, practical, and beginner-friendly.

If the status is identified, populate the plant field
and set the message field to null.

For all other statuses, set the plant field to null
and provide a helpful message explaining the outcome.
"""

def analyze_plant_image(image_bytes: bytes) -> AnalysisResponse:
    encoded_image = base64.b64encode(image_bytes).decode("utf-8")
    inputs = [
        {
            "type": "text",
            "text": PLANT_ANALYSIS_PROMPT
        },
        {
            "type": "image",
            "data": encoded_image,
            "mime_type": "image/jpeg"
        }
    ]
    response = client.interactions.create(
        model=GEMINI_MODEL,
        input=inputs,
        store=False,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": AnalysisResponse.model_json_schema()
        }
    )
    if not response.output_text:
        raise ValueError("Gemini returned an empty response")

    return AnalysisResponse.model_validate_json(response.output_text)