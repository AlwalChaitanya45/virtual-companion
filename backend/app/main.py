from fastapi import FastAPI
from app.routers import health

app = FastAPI(
    title="Virtual Companion API",
    version="0.1.0"
)

app.include_router(health.router)


@app.get("/")
def root():
    return {"message": "Virtual Companion backend is running"}
