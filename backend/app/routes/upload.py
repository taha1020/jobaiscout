from fastapi import APIRouter, UploadFile, File

from app.services.cv_parser import extract_text_from_file
from app.services.ai_analyzer import analyze_cv
from app.services.job_search import search_jobs
from app.services.job_matcher import evaluate_job_match

router = APIRouter()


@router.post("/upload-cv")
async def upload_cv(file: UploadFile = File(...)):

    extracted_text = await extract_text_from_file(file)

    ai_analysis = await analyze_cv(extracted_text)

    skills = ai_analysis.get("Skills", [])

    jobs = await search_jobs(skills)

    evaluated_jobs = await evaluate_job_match(
        ai_analysis,
        jobs
    )

    return {
        "filename": file.filename,
        "analysis": ai_analysis,
        "jobs": evaluated_jobs
    }