import json
from typing import List

from sqlalchemy.orm import Session

from dao import common_dao, source_dao
from dao.source_dao import (
    get_data_source_infos,
    add_mq_event_schema,
    add_column_info,
    add_event_column_relation,
    add_data_source,
    get_column_type_id,
    get_data_source_names,
)
from db.db_model import MqEventSchema, ColumnInfo, EventColumnRelation, DataSource
from schema.common_schema import CommonResponseSchema
from schema.source_schema import (
    SourceSearchResponseSchema,
    MqDataSourceInfoSchema,
    FieldSchema,
    SearchSourceNameResponseSchema,
    DataSourceInfoSchema,
    SourceAddRequestSchema,
    SourceDetailResponseSchema,
    MqEventDetailSchema,
)


def get_source_detail_handler(
    db: Session, source_name: str = None, source_type_name: str = None
) -> SourceDetailResponseSchema:
    """获取数据源详情."""
    if source_type_name in ["Kafka", "Pulsar"]:
        detail_info = source_dao.get_mq_event_info_by_name(db, source_name)
        if detail_info:
            # 将detail_info转换为json串
            data = MqEventDetailSchema(
                app_id=detail_info.app_id,
                event_name=detail_info.event_name,
                mq_type="Kafka" if detail_info.mq_type == 1 else "Pulsar",
                cluster=source_dao.get_mq_cluster_name_by_id(
                    db, detail_info.cluster_id, detail_info.mq_type
                ),
                topic=detail_info.topic,
                data_format="Json" if detail_info.data_format == 0 else "Protobuf",
                description=detail_info.description,
                user_name=detail_info.user_name,
                schema_file="",
                time_field_name=detail_info.time_field_name,
                time_field_type=(
                    "Timestamp" if detail_info.time_field_type == 1 else "DateTime"
                ),
                is_hour_partitions=(
                    "True" if detail_info.is_hour_partitions == 1 else "False"
                ),
            )

            data = json.dumps(data.dict())
            schema_file = json.loads(detail_info.schema_file)
            data = json.loads(data)
            data["schema_file"] = schema_file
            json_str = json.dumps(data)
            return SourceDetailResponseSchema(data=json_str)
    return SourceDetailResponseSchema(
        data='{"code": 501, "msg": "source_type not supported"}'
    )


def search_source_name_handler(
    db: Session, name_matcher: str, source_type: int
) -> SearchSourceNameResponseSchema:
    """查询数据源名称."""
    if source_type == 1:
        data = get_data_source_names(db, name_matcher, 1)
    elif source_type == 2:
        data = get_data_source_names(db, name_matcher, 2)
    else:
        data = []
    return SearchSourceNameResponseSchema(data=data)


def search_data_source_handler(
    db: Session,
    source_name: str = None,
    user_name: str = None,
    limit: int = 10,
    page: int = 1,
) -> SourceSearchResponseSchema:
    """查询数据源信息."""
    total, source_infos = get_data_source_infos(db, source_name, user_name, limit, page)
    data = []
    for source_info in source_infos:
        item = DataSourceInfoSchema(
            id=source_info.id,
            app_name=common_dao.get_appname_by_id(db, source_info.app_id),
            source_name=source_info.name,
            source_type_name=source_dao.get_source_type_name_by_id(
                db, source_info.source_type
            ),
            status=source_info.status,
            user_name=source_info.user_name,
            remark=source_info.remark,
            c_time=source_info.c_time.strftime("%Y-%m-%d %H:%M:%S"),
            u_time=source_info.u_time.strftime("%Y-%m-%d %H:%M:%S"),
        )
        data.append(item)
    return SourceSearchResponseSchema(count=total, data=data)


def check_add_source_request(
    db: Session,
    request_body: SourceAddRequestSchema,
):
    """校验添加数据源请求."""
    # 验证source_name的唯一性
    source_name = request_body.source_name
    res = source_dao.get_data_source_by_name(db, source_name)
    if res:
        return False, "source_name already exists"

    return True, ""


def add_source_handler(
    db: Session,
    request_body: SourceAddRequestSchema,
) -> CommonResponseSchema:
    """添加数据源."""
    # 前置数据校验
    bret, msg = check_add_source_request(db, request_body)
    if not bret:
        return CommonResponseSchema(code=502, msg=msg)
    # mq数据源: 1 kafka, 2 pulsar
    if request_body.source_type == 1 or request_body.source_type == 2:
        source_name = request_body.source_name
        mq_data_source_info = MqDataSourceInfoSchema(**request_body.source_info)
        schema_json = gen_schema_json(source_name, mq_data_source_info.fields)
        # 获取时间字段的类型
        time_field_name = mq_data_source_info.time_field_name
        time_field_type_id = -1
        if mq_data_source_info.time_field_name:
            for field in mq_data_source_info.fields:
                if field.field_name == mq_data_source_info.time_field_name:
                    time_field_type_id = get_column_type_id(db, field.field_type)
                    break
        # 添加mq_event
        mq_event = MqEventSchema(
            app_id=request_body.app_id,
            event_name=source_name,
            mq_type=request_body.source_type,
            cluster_id=mq_data_source_info.cluster_id,
            topic=mq_data_source_info.topic_name,
            data_format=mq_data_source_info.data_format,
            description=request_body.source_desc,
            user_name=request_body.user_name,
            schema_file=schema_json,
            time_field_name=time_field_name,
            time_field_type=time_field_type_id,
        )
        event_id = add_mq_event_schema(db, mq_event)

        # 添加column_info和event_column_relation
        for field in mq_data_source_info.fields:
            if field.parent_field_name:
                continue
            column = ColumnInfo(
                column_name=field.field_name,
                type_id=get_column_type_id(db, field.field_type),
                remark=field.field_desc,
            )
            column_id = add_column_info(db, column)
            relation = EventColumnRelation(
                event_id=event_id,
                event_type=1,
                column_id=column_id,
                remark=column.remark,
            )
            add_event_column_relation(db, relation)
            for sub_field in mq_data_source_info.fields:
                if sub_field.parent_field_name == field.field_name:
                    sub_column = ColumnInfo(
                        column_name=sub_field.field_name,
                        type_id=get_column_type_id(db, sub_field.field_type),
                        remark=sub_field.field_desc,
                        parent_id=column_id,
                    )
                    sub_column_id = add_column_info(db, sub_column)
                    sub_relation = EventColumnRelation(
                        event_id=event_id,
                        event_type=1,
                        column_id=sub_column_id,
                        remark=sub_column.remark,
                    )
                    add_event_column_relation(db, sub_relation)

        # 添加数据源信息
        data_source = DataSource(
            app_id=request_body.app_id,
            source_name=source_name,
            source_type=request_body.source_type,
            user_name=request_body.user_name,
            remark=request_body.source_desc,
        )
        add_data_source(db, data_source)
        return CommonResponseSchema(code=0, msg="success")

    else:
        return CommonResponseSchema(code=501, msg="source_type not supported")


def gen_schema_json(name: str, fields: List[FieldSchema], parent_field_name="") -> str:
    """
    生成schema json.
    args:
        name: schema名称（必须由数字、字母和下划线组成，且不以数字开头）
        fields: 字段列表
        parent_field_name: 父字段名称

    return: schema json
    """
    schema_json = {"type": "record", "name": name, "fields": []}
    for field in fields:
        if field.parent_field_name != parent_field_name:
            continue
        schema_json["fields"].append(
            {
                "default": None,
                "name": field.field_name,
                "type": ["null", convert_to_schema_type(field, fields)],
            }
        )
    return json.dumps(schema_json)


def convert_to_schema_type(field: FieldSchema, fields: List[FieldSchema]):
    """转化为avro schema的类型."""
    if field.field_type in ["string", "uint64", "DateTime"]:
        return "string"
    elif field.field_type in ["uint8", "uint16", "int8", "int16", "int32"]:
        return "int"
    elif field.field_type in ["uint32", "int64", "Timestamp"]:
        return "long"
    elif field.field_type in ["float"]:
        return "float"
    elif field.field_type in ["double"]:
        return "double"
    elif field.field_type in ["bool"]:
        return "boolean"
    elif field.field_type == "map<string,string>":
        return {"type": "map", "values": "string"}
    elif field.field_type == "vector<string>":
        return {"type": "array", "items": "string"}
    elif field.field_type == "struct":
        return json.loads(
            gen_schema_json(field.field_name.upper(), fields, field.field_name)
        )
    elif field.field_type == "vector<struct>":
        return {
            "type": "array",
            "items": json.loads(
                gen_schema_json(field.field_name.upper(), fields, field.field_name)
            ),
        }
    else:
        raise Exception(f"unknown field type: {field.field_type}")
