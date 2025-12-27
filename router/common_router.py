from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from db import database
from schema.common_schema import CommonResponseDataSchema
from service import common_service

router = APIRouter(
    tags=["common"],
    prefix="/common",
)


@router.get("/get_app_list", response_model=CommonResponseDataSchema)
def get_app_list(db: Session = Depends(database.get_db)):
    return common_service.get_app_list_handler(db)


@router.get("/get_cluster_list", response_model=CommonResponseDataSchema)
def get_cluster_list(db: Session = Depends(database.get_db), source_type: int = 1):
    return common_service.get_cluster_list_handler(db, source_type)
