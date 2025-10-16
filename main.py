from fastapi import FastAPI
from app.routes.log_routes import router as log_router

app = FastAPI(title="Simple API Logging Service")

app.include_router(log_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Logging API!"}
