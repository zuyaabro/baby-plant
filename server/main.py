from fastapi import FastAPI

app = FastAPI()

@app.get("/api/health")
def health_check():
    return {
            "status": "ok",
            "message": "Baby Plant API is running"
            }