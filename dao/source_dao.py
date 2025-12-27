from typing import Optional, List, Tuple

from sqlalchemy.orm import Session

from db.db_model import (
    DataSource,
    MqEventSchema,
    ColumnInfo,
    EventColumnRelation,
    ColumnType,
    DataSourceType,
    KafkaClusterDetail,
    PulsarClusterDetail,
)


def get_mq_cluster_name_by_id(db: Session, cluster_id: int, mq_type: int) -> str:
    """根据cluster_id获取mq_cluster_name."""
    if mq_type == 1:  # Kafka
        res = (
            db.query(KafkaClusterDetail.name)
            .filter(KafkaClusterDetail.id == cluster_id)
            .first()
        )
    elif mq_type == 2:  # Pulsar
        res = (
            db.query(PulsarClusterDetail.name)
            .filter(PulsarClusterDetail.id == cluster_id)
            .first()
        )
    else:
        return ""
    return res[0] if res else ""


def get_mq_event_info_by_name(
    db: Session,
    event_name: str,
) -> Optional[MqEventSchema]:
    """根据event_name获取mq_event信息."""
    res = db.query(MqEventSchema).filter(MqEventSchema.event_name == event_name).first()
    return res


def get_data_source_by_name(
    db: Session,
    source_name: str,
) -> Optional[DataSource]:
    """根据source_name获取数据源信息."""
    res = db.query(DataSource).filter(DataSource.name == source_name).first()
    return res if res else None


def get_data_source_names(
    db: Session,
    name_matcher: str = None,
    source_type: int = None,
) -> List[str]:
    """查询数据源名称."""
    res = (
        db.query(DataSource.name)
        .filter(DataSource.name.like(f"%{name_matcher}%"))
        .filter(DataSource.source_type == source_type, DataSource.status == 1)
        .limit(10)
    )
    return [item[0] for item in res]


def get_data_source_infos(
    db: Session,
    source_name: str = None,
    user_name: str = None,
    limit: int = 10,
    page: int = 1,
) -> Tuple[int, Optional[List[DataSource]]]:
    """获取数据源信息列表.
    Args:
        db (Session): 数据库连接
        source_name (str, optional): 数据源名称. Defaults to None.
        user_name (str, optional): 用户名称. Defaults to None.
        limit (int, optional): 每页数量. Defaults to 10.
        page (int, optional): 页码. Defaults to 1.

    Returns:
        Tuple[int, Optional[List[DataSource]]]: 总数和数据源信息列表
    """
    # 构造查询条件
    all_filters = []
    if source_name is not None:
        all_filters.append(DataSource.name.like(f"%{source_name}%"))
    if user_name is not None:
        all_filters.append(DataSource.user_name.like(f"%{user_name}%"))

    # 查询
    res = (
        db.query(DataSource)
        .filter(*all_filters)
        .order_by(DataSource.c_time.desc(), DataSource.u_time.desc())
        .offset(limit * (page - 1))
        .limit(limit)
        .all()
    )
    # 统计总数
    total = db.query(DataSource).filter(*all_filters).count()

    if not res:
        return total, []
    return total, res


def add_mq_event_schema(db: Session, mq_event: MqEventSchema) -> int:
    """添加mq_event信息."""
    db.add(mq_event)
    db.commit()
    return mq_event.id


def add_column_info(db: Session, column: ColumnInfo) -> int:
    """添加column信息."""
    db.add(column)
    db.commit()
    return column.id


def add_event_column_relation(db: Session, relation: EventColumnRelation) -> bool:
    """添加event_column_relation信息."""
    db.add(relation)
    db.commit()
    return True


def add_data_source(db: Session, data_source: DataSource) -> bool:
    """添加数据源信息."""
    db.add(data_source)
    db.commit()
    return True


def get_mq_event_info(
    db: Session,
    event_name: str,
) -> Optional[MqEventSchema]:
    """根据event_name和app_id获取mq_event信息."""
    res = (
        db.query(MqEventSchema)
        .filter(
            MqEventSchema.event_name == event_name,
        )
        .first()
    )

    return res


def update_mq_event_partition_type(
    db: Session, event_id: int, is_hour_partitions: int
) -> bool:
    """更新mq_event的分区类型."""
    db.query(MqEventSchema).filter(MqEventSchema.id == event_id).update(
        {MqEventSchema.is_hour_partitions: is_hour_partitions}
    )
    db.commit()
    return True


def get_column_type_id(db: Session, type_name: str) -> int:
    """根据type获取column_type_id."""
    res = db.query(ColumnType.id).filter(ColumnType.name == type_name).first()
    return res[0] if res else None


def get_source_type_name_by_id(db: Session, source_type: int) -> str:
    """根据source_type获取source_type_name."""
    res = db.query(DataSourceType.name).filter(DataSourceType.id == source_type).first()
    return res[0] if res else None
