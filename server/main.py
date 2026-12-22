from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

from routes.analyze import router

app = FastAPI()
app.include_router(router)

@app.get("/api/health")
def health_check():
    return {
            "status": "ok",
            "message": "Baby Plant API is running"
            }
    
