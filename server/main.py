from fastapi import FastAPI
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from utils.rate_limiter import limiter
from fastapi import Request
from fastapi.responses import JSONResponse

load_dotenv()

from routes.analyze import router

app = FastAPI()

app.state.limiter = limiter

def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Analysis limit reached. Please try again later."
        }
    )

app.add_exception_handler(
    RateLimitExceeded,
    rate_limit_handler
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

app.include_router(router)

@app.get("/api/health")
def health_check():
    return {
            "status": "ok",
            "message": "Baby Plant API is running"
            }
    
