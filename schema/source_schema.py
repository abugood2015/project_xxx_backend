from typing import List
from pydantic import BaseModel
from sqlalchemy.dialects.postgresql import Any


class DataSourceInfoSchema(BaseModel):
    id: int
    app_name: str
    source_name: str
    source_type_name: str
    user_name: str
    status: int
    c_time: str
    u_time: str
    remark: str = ""


class SourceSearchResponseSchema(BaseModel):
    code: int = 0
    msg: str = "success"
    count: int = 0
    data: List[DataSourceInfoSchema] = []


class SourceAddRequestSchema(BaseModel):
    app_id: int
    source_name: str
    source_type: int
    user_name: str
    source_desc: str = ""
    source_info: dict = {}  # 用于存储不同类型数据源的信息


class FieldSchema(BaseModel):
    parent_field_name: str
    field_name: str
    field_type: str
    field_desc: str = ""


class MqDataSourceInfoSchema(BaseModel):
    cluster_id: int
    topic_name: str
    data_format: int
    time_field_name: str
    fields: List[FieldSchema]


class MqEventDetailSchema(BaseModel):
    app_id: int = 0
    event_name: str = ""
    mq_type: str = ""
    cluster: str = ""
    topic: str = ""
    data_format: str = ""
    description: str = ""
    user_name: str = ""
    schema_file: str = ""
    time_field_name: str = ""
    time_field_type: str = -1
    is_hour_partitions: str = "True"


class SearchSourceNameResponseSchema(BaseModel):
    code: int = 0
    msg: str = "success"
    data: List[str] = []


class SourceDetailResponseSchema(BaseModel):
    code: int = 0
    msg: str = "success"
    data: str = ""  # json字符串
