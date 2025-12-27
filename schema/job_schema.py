from pydantic import BaseModel
from typing import List


class JobInfoSchema(BaseModel):
    id: int
    app_name: str
    job_name: str
    description: str
    job_mode: str
    source_type: str
    sink_type: str
    source_name: str
    user_name: str
    url: str
    status: int
    c_time: str
    u_time: str


class JobSearchRequestSchema(BaseModel):
    job_name: str = ""
    user_name: str = ""


class JobSearchResponseSchema(BaseModel):
    code: int = 0
    msg: str = "success"
    count: int = 0
    data: List[JobInfoSchema] = []


class JobAddRequestSchema(BaseModel):
    source_name: str
    source_type: int
    sink_type: int
    user_name: str
    job_desc: str
    job_info: dict = {}


class KafkaToHiveJobInfoSchema(BaseModel):
    is_hour_partitions: int
