from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db import database
from schema.common_schema import CommonResponseSchema
from schema.job_schema import JobSearchResponseSchema, JobAddRequestSchema
from service import job_service

router = APIRouter(
    tags=["joblist"],
    prefix="/joblist",
)


@router.get("/search", response_model=JobSearchResponseSchema)
def search_job(
    db: Session = Depends(database.get_db),
    job_name: str = None,
    user_name: str = None,
    limit: int = 10,
    page: int = 1,
) -> JobSearchResponseSchema:
    return job_service.search_job_handler(db, job_name, user_name, limit, page)


@router.post("/add", response_model=CommonResponseSchema)
def add_job(
    request_body: JobAddRequestSchema,
    db: Session = Depends(database.get_db),
) -> CommonResponseSchema:
    return job_service.add_job_handler(db, request_body)
