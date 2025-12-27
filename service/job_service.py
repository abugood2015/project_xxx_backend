from sqlalchemy.orm import Session

from dao import job_dao
from dao.job_dao import get_job_infos, add_deploy_task
from dao.source_dao import get_mq_event_info, update_mq_event_partition_type
from db.db_model import AutoDeployMqToHiveTask
from schema.common_schema import CommonResponseSchema
from schema.job_schema import (
    JobSearchResponseSchema,
    JobAddRequestSchema,
    KafkaToHiveJobInfoSchema,
    JobInfoSchema,
)


def search_job_handler(
    db: Session, job_name: str, user_name: str, limit: int, page: int
) -> JobSearchResponseSchema:
    """查询任务信息."""
    total, job_infos = get_job_infos(db, job_name, user_name, limit, page)
    data = []
    for job_info in job_infos:
        item = JobInfoSchema(
            id=job_info.id,
            app_name=job_info.app_name,
            job_name=job_info.name,
            description=job_info.description,
            job_mode=job_info.job_mode,
            source_type=job_info.source_type,
            sink_type=job_info.sink_type,
            source_name=job_info.source_name,
            user_name=job_info.user_name,
            status=job_info.status,
            url=job_info.url,
            c_time=job_info.c_time.strftime("%Y-%m-%d %H:%M:%S"),
            u_time=job_info.u_time.strftime("%Y-%m-%d %H:%M:%S"),
        )
        data.append(item)
    return JobSearchResponseSchema(count=total, data=data)


def add_job_handler(
    db: Session,
    request_body: JobAddRequestSchema,
) -> CommonResponseSchema:
    """新增任务."""
    # kafka to hive
    if request_body.source_type in (1, 2) and request_body.sink_type == 3:
        mq_event = get_mq_event_info(db, request_body.source_name)
        # 判断事件是否已部署
        deploy_task = job_dao.get_deploy_task_by_event_id(db, mq_event.id)
        if deploy_task:
            return CommonResponseSchema(code=200, msg="事件已部署, 请勿重复提交")
        job_info = KafkaToHiveJobInfoSchema(**request_body.job_info)
        update_mq_event_partition_type(db, mq_event.id, job_info.is_hour_partitions)
        task = AutoDeployMqToHiveTask(
            event_id=mq_event.id,
            status=0,
        )
        add_deploy_task(db, task)
    else:
        return CommonResponseSchema(code=200, msg="暂不支持该类型任务")
    return CommonResponseSchema(code=0, msg="success")
