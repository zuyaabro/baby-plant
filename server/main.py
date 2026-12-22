from fastapi import FastAPI
from routes.analyze import router 

app = FastAPI()

app.include_router(router)

@app.get("/api/health")
def health_check():
    return {
            "status": "ok",
            "message": "Baby Plant API is running"
            }
    
