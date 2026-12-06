
from fastapi import FastAPI
from app.routers import resume
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Resume Builder API",
    description="Backend API for AI Resume Builder",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resume.router)


@app.get("/")
def home():
    return {
        "success": True,
        "message": "AI Resume Builder Backend is running!"
    }


@app.get("/health")
def health_check():
    return {
        "success": True,
        "status": "healthy"
    }
