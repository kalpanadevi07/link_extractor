from fastapi import FastAPI
from routes.extract_routes import router as extract_router

app = FastAPI(
    title="Universal Link Extractor API",
    version="1.0.0"
)

app.include_router(
    extract_router,
    prefix="/api",
    tags=["Link Extraction"]
)
