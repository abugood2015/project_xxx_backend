from typing import List, Type, Optional

from sqlalchemy.orm import Session

from db.db_model import AppInfo, PulsarClusterDetail, KafkaClusterDetail


def get_app_list_info(
    db: Session,
) -> List[Type[AppInfo]]:
    """获取app列表信息."""
    res = db.query(AppInfo).all()
    return res


def get_pulsar_cluster_list_info(
    db: Session,
) -> List[Type[PulsarClusterDetail]]:
    """获取pulsar集群列表信息."""
    res = db.query(PulsarClusterDetail).all()
    return res


def get_kafka_cluster_list_info(
    db: Session,
) -> List[Type[KafkaClusterDetail]]:
    """获取kafka集群列表信息."""
    res = db.query(KafkaClusterDetail).all()
    return res


def get_appname_by_id(
    db: Session,
    app_id: int,
) -> Optional[str]:
    """根据app_id获取app_name."""
    res = db.query(AppInfo.app_name).filter(AppInfo.app_id == app_id).first()
    if res:
        return res[0]
    return str(app_id)
