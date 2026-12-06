
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.models.resume import ResumeRequest
from app.services.resume_service import generate_resume_pdf
from app.services.ai_service import improve_resume

router = APIRouter(
    prefix="/api/resume",
    tags=["Resume Builder"]
)


# Generate AI-Improved Resume PDF
@router.post("/generate")
def generate_resume_endpoint(
    resume: ResumeRequest,
    use_ai: bool = True,
    template: str = "modern"
):
    try:
        if template not in ["modern", "minimal", "creative"]:
            raise HTTPException(
                status_code=400,
                detail="Invalid template. Choose modern, minimal or creative."
            )

        if use_ai:
            improved_data = improve_resume(resume)

            resume = ResumeRequest.model_validate({
                **resume.model_dump(),
                **improved_data
            })

        pdf = generate_resume_pdf(resume, template=template)

        return StreamingResponse(
            pdf,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                'attachment; filename="generated_resume.pdf"'
            }
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Resume generation failed: {str(error)}"
        )


# Improve Complete Resume Using AI
@router.post("/improve")
def improve_resume_endpoint(resume: ResumeRequest):
    try:
        improved_data = improve_resume(resume)

        return {
            "success": True,
            "improved_resume": improved_data
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Resume improvement failed: {str(error)}"
        )
