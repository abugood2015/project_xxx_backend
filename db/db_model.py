# coding: utf-8
from sqlalchemy import Column, String, TIMESTAMP, text, Text, VARCHAR
from sqlalchemy.dialects.mysql import BIGINT, INTEGER, TINYINT
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
metadata = Base.metadata


class PulsarClusterDetail(Base):
    __tablename__ = "PulsarClusterDetail"
    __table_args__ = {"comment": "pulsar集群信息"}

    id = Column(INTEGER(11), primary_key=True)
    name = Column(
        String(100, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="集群名称",
    )
    service_url = Column(
        String(200, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="数据消费的地址",
    )
    admin_url = Column(
        String(200, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="HTTP管理地址",
    )
    remark = Column(
        String(200, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="备注",
    )
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )


class KafkaClusterDetail(Base):
    __tablename__ = "KafkaClusterDetail"
    __table_args__ = {"comment": "kafka集群信息"}

    id = Column(INTEGER(11), primary_key=True)
    name = Column(
        String(100, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="集群名称",
    )
    brokers = Column(
        String(200, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="broker地址",
    )
    remark = Column(
        String(200, "utf8mb4_unicode_ci"), server_default=text("''"), comment="备注"
    )
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )


class DataSource(Base):
    __tablename__ = "data_source"
    __table_args__ = {"comment": "数据源信息表"}

    id = Column(BIGINT(20), primary_key=True)
    app_id = Column(
        INTEGER(11), nullable=False, server_default=text("'0'"), comment="业务线"
    )
    name = Column(
        VARCHAR(50), nullable=False, server_default=text("''"), comment="数据源名称"
    )
    source_type = Column(
        INTEGER(11), nullable=False, server_default=text("'-1'"), comment="数据源类型"
    )
    status = Column(
        TINYINT(4),
        server_default=text("'0'"),
        comment="状态,0 待审核,1 已审核, -1已下线",
    )
    user_name = Column(
        VARCHAR(50), nullable=False, server_default=text("''"), comment="创建用户"
    )
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )
    remark = Column(
        VARCHAR(200), nullable=False, server_default=text("''"), comment="备注"
    )


class DataSourceType(Base):
    __tablename__ = "data_source_type"
    __table_args__ = {"comment": "数据源类型表"}

    id = Column(INTEGER(11), primary_key=True)
    name = Column(
        String(50), nullable=False, server_default=text("''"), comment="数据源类型名称"
    )
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )
    remark = Column(
        String(200), nullable=False, server_default=text("''"), comment="备注"
    )


class JobInfo(Base):
    __tablename__ = "job_info"
    __table_args__ = {"comment": "job基本信息表"}

    id = Column(INTEGER(11), primary_key=True)
    app_name = Column(String(50, "utf8mb4_unicode_ci"), comment="业务线")
    name = Column(
        String(255, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="作业名称",
    )
    description = Column(String(255, "utf8mb4_unicode_ci"), comment="任务描述")
    job_mode = Column(
        String(50, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="运行模式，batch or stream",
    )
    source_type = Column(
        String(50, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="输入类型",
    )
    sink_type = Column(
        String(50, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="输出类型",
    )
    source_name = Column(
        String(50, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="输入源名称",
    )
    user_name = Column(
        String(50, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="用户名",
    )
    env = Column(Text(collation="utf8mb4_unicode_ci"), comment="env配置")
    config = Column(Text(collation="utf8mb4_unicode_ci"), comment="最终的config")
    url = Column(
        String(255, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="作业底层对应的ds或xxxflow地址",
    )
    status = Column(
        TINYINT(4),
        server_default=text("'0'"),
        comment="状态, 0未处理, 1成功处理, -1失败.",
    )
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )


class AppInfo(Base):
    __tablename__ = "AppInfo"

    app_id = Column(INTEGER(10), primary_key=True)
    app_name = Column(
        String(256, "utf8mb4_unicode_ci"), nullable=False, server_default=text("''")
    )
    kafka_cluster = Column(
        String(1024, "utf8mb4_unicode_ci"), nullable=False, server_default=text("''")
    )
    common_def_id = Column(INTEGER(10), nullable=False, server_default=text("'0'"))
    common_event_name = Column(
        String(1024, "utf8mb4_unicode_ci"), nullable=False, server_default=text("''")
    )
    ignore_appid_suffix = Column(TINYINT(4), nullable=False, server_default=text("'0'"))
    is_hello = Column(TINYINT(4), nullable=False, server_default=text("'0'"))
    reuse = Column(TINYINT(4), nullable=False, server_default=text("'0'"))
    status = Column(TINYINT(4), nullable=False, server_default=text("'0'"))
    created = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))
    updated = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP")
    )


class ColumnInfo(Base):
    __tablename__ = "column_info"
    __table_args__ = {"comment": "字段表"}

    id = Column(BIGINT(20), primary_key=True)
    parent_id = Column(
        BIGINT(20), nullable=False, server_default=text("'-1'"), comment="父字段id"
    )
    name = Column(
        String(50), nullable=False, server_default=text("''"), comment="字段名称"
    )
    type_id = Column(
        INTEGER(11), nullable=False, server_default=text("'-1'"), comment="字段类型id"
    )
    status = Column(
        TINYINT(4),
        nullable=False,
        server_default=text("'1'"),
        comment="字段状态 ，-1 删除 0-停用 1-启用",
    )
    create_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    update_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )
    remark = Column(
        String(200), nullable=False, server_default=text("''"), comment="备注"
    )


class ColumnType(Base):
    __tablename__ = "column_type"
    __table_args__ = {"comment": "字段类型表"}

    id = Column(INTEGER(11), primary_key=True)
    name = Column(
        String(50), nullable=False, server_default=text("''"), comment="字段类型名称"
    )
    create_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    remark = Column(
        String(200), nullable=False, server_default=text("''"), comment="备注"
    )


class AutoDeployMqToHiveTask(Base):
    __tablename__ = "auto_deploy_mq_to_hive_task"
    __table_args__ = {"comment": "mq_to_hive事件部署任务表"}

    id = Column(BIGINT(20), primary_key=True)
    event_id = Column(
        BIGINT(20),
        nullable=False,
        server_default=text("'-1'"),
        comment="需要部署的mq_to_hive事件id",
    )
    type = Column(
        TINYINT(6),
        nullable=False,
        server_default=text("'0'"),
        comment="部署类型， 0-新增 1-update",
    )
    flow = Column(
        BIGINT(20), nullable=False, server_default=text("'0'"), comment="当前部署步骤"
    )
    status = Column(
        INTEGER(11),
        server_default=text("'1'"),
        comment="状态 ，-1-失败 0-待处理 1-完成 2-执行中",
    )
    msg = Column(String(200), server_default=text("''"), comment="出错信息")
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )


class EventColumnRelation(Base):
    __tablename__ = "event_column_relation"
    __table_args__ = {"comment": "事件字段关系表"}

    id = Column(BIGINT(20), primary_key=True)
    event_id = Column(
        BIGINT(20), nullable=False, server_default=text("'-1'"), comment="事件id"
    )
    event_type = Column(
        INTEGER(11), nullable=False, server_default=text("'-1'"), comment="事件类型"
    )
    column_id = Column(
        BIGINT(20), nullable=False, server_default=text("'-1'"), comment="字段id"
    )
    create_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    update_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )
    remark = Column(
        String(200), nullable=False, server_default=text("''"), comment="备注"
    )


class MqEventSchema(Base):
    __tablename__ = "mq_event_schema"
    __table_args__ = {"comment": "消息队列topic对应schema表"}

    id = Column(INTEGER(11), primary_key=True)
    event_name = Column(
        String(100, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="事件名，会用于创建任务名和hive表名",
    )
    app_id = Column(
        INTEGER(11), nullable=False, server_default=text("'0'"), comment="业务线"
    )
    mq_type = Column(
        TINYINT(4),
        nullable=False,
        server_default=text("'0'"),
        comment="1代表kafka,2代表pulsar",
    )
    cluster_id = Column(
        INTEGER(11),
        nullable=False,
        server_default=text("'-1'"),
        comment="消息队列集群id",
    )
    topic = Column(
        String(100, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="topic名称",
    )
    data_format = Column(
        TINYINT(4),
        nullable=False,
        server_default=text("'0'"),
        comment="topic的数据格式，0代表json，1代表pb",
    )
    description = Column(String(100, "utf8mb4_unicode_ci"), comment="描述")
    user_name = Column(
        String(50, "utf8mb4_unicode_ci"),
        nullable=False,
        server_default=text("''"),
        comment="创建用户",
    )
    schema_file = Column(
        Text(collation="utf8mb4_unicode_ci"),
        nullable=False,
        comment="topic的avro schema信息",
    )
    time_field_name = Column(
        String(50, "utf8mb4_unicode_ci"),
        server_default=text("''"),
        comment="时间分区字段",
    )
    time_field_type = Column(
        TINYINT(4),
        server_default=text("'-1'"),
        comment="时间分区字段类型，0是DateTime类型，1是Timestamp类型",
    )
    is_hour_partitions = Column(
        TINYINT(4), server_default=text("'0'"), comment="是否小时分区，0不是，1是"
    )
    c_time = Column(
        TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"), comment="创建时间"
    )
    u_time = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="最后一次修改时间",
    )
