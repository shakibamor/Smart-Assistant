from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.utils.pdf_processor import extract_text_from_pdf
from app.services.gemini_service import compare_resume_with_job
from app.models.schemas import RecommendationResponse

router = APIRouter(prefix="/api/comparison", tags=["comparison"])


@router.post("/analyze", response_model=RecommendationResponse)
async def analyze_resume(
    resume: UploadFile = File(..., description="Resume PDF file"),
    job_description: str = Form(..., description="Job description text")
) -> RecommendationResponse:
    """
    Analyze resume against job description and provide recommendations.
    
    - **resume**: PDF file containing the resume
    - **job_description**: Job description text
    
    Returns recommendations for improving the resume to match the job description.
    """
    try:
        # Read and validate PDF
        if resume.content_type != "application/pdf":
            raise HTTPException(
                status_code=400,
                detail="File must be a PDF. Received: " + resume.content_type
            )
        
        if not job_description.strip():
            raise HTTPException(
                status_code=400,
                detail="Job description cannot be empty"
            )
        
        # Extract text from PDF
        pdf_bytes = resume.file.read()
        resume_text = extract_text_from_pdf(pdf_bytes)
        
        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from PDF. Please ensure the PDF contains readable text."
            )
        
        # Analyze using Gemini
        recommendations = compare_resume_with_job(resume_text, job_description)
        
        return recommendations
        
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred: {str(e)}"
        )
