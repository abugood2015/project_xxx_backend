from sqlalchemy.orm import Session

from dao import common_dao
from schema.common_schema import CommonResponseDataSchema


def get_app_list_handler(
    db: Session,
) -> CommonResponseDataSchema:
    """获取app列表."""
    app_info_list = common_dao.get_app_list_info(db)
    data = []
    for app_info in app_info_list:
        data.append(
            {
                "app_id": app_info.app_id,
                "app_name": app_info.app_name,
            }
        )
    return CommonResponseDataSchema(data=data)


def get_cluster_list_handler(db: Session, source_type: int) -> CommonResponseDataSchema:
    """获取集群列表."""
    if source_type == 1:
        cluster_info_list = common_dao.get_kafka_cluster_list_info(db)
    else:
        cluster_info_list = common_dao.get_pulsar_cluster_list_info(db)
    data = []
    for cluster_info in cluster_info_list:
        data.append(
            {
                "cluster_id": cluster_info.id,
                "cluster_name": cluster_info.name,
            }
        )
    return CommonResponseDataSchema(data=data)
