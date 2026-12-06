
from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.models.resume import ResumeRequest
from app.services.resume_service import generate_resume_pdf

router = APIRouter(
    prefix="/api/resume",
    tags=["Resume Builder"]
)


@router.post("/generate")
def generate_resume(resume: ResumeRequest):

    pdf = generate_resume_pdf(resume)

    filename = "generated_resume.pdf"

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
            f'attachment; filename="{filename}"'
        }
    )
