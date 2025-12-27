from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db import database
from schema.common_schema import CommonResponseSchema
from schema.source_schema import (
    SourceSearchResponseSchema,
    SourceAddRequestSchema,
    SearchSourceNameResponseSchema,
    SourceDetailResponseSchema,
)
from service.source_service import (
    search_data_source_handler,
    add_source_handler,
    search_source_name_handler,
    get_source_detail_handler,
)

router = APIRouter(
    tags=["sourcelist"],
    prefix="/sourcelist",
)


@router.get("/search", response_model=SourceSearchResponseSchema)
def search_source(
    db: Session = Depends(database.get_db),
    source_name: str = None,
    user_name: str = None,
    limit: int = 10,
    page: int = 1,
) -> SourceSearchResponseSchema:
    return search_data_source_handler(db, source_name, user_name, limit, page)


@router.post("/add", response_model=CommonResponseSchema)
def add_source(
    request_body: SourceAddRequestSchema,
    db: Session = Depends(database.get_db),
) -> CommonResponseSchema:
    return add_source_handler(db, request_body)


@router.get("/search_source_name", response_model=SearchSourceNameResponseSchema)
def search_source_name(
    db: Session = Depends(database.get_db),
    name_matcher: str = None,
    source_type: int = None,
) -> SearchSourceNameResponseSchema:
    return search_source_name_handler(db, name_matcher, source_type)


@router.get("/source_detail", response_model=SourceDetailResponseSchema)
def get_source_detail(
    db: Session = Depends(database.get_db),
    source_name: str = None,
    source_type_name: str = None,
):
    return get_source_detail_handler(db, source_name, source_type_name)
