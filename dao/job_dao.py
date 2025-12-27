from typing import Optional, List, Tuple

from sqlalchemy.orm import Session

from db.db_model import JobInfo, AutoDeployMqToHiveTask


def get_job_infos(
    db: Session, job_name: str, user_name: str, limit: int, page: int
) -> Tuple[int, Optional[List[JobInfo]]]:
    """获取任务信息列表.

    Args:
        db (Session): db会话
        job_name (str): 任务名称
        user_name (str): 用户名称
        limit (int): 分页大小
        page (int): 页码

    Returns:
        Tuple[int, Optional[List[JobInfo]]]: 总数和任务信息列表
    """
    # 构造查询条件
    all_filters = []
    if job_name is not None:
        all_filters.append(JobInfo.name.like(f"%{job_name}%"))
    if user_name is not None:
        all_filters.append(JobInfo.user_name.like(f"%{user_name}%"))

    # 查询
    res = (
        db.query(JobInfo)
        .filter(*all_filters)
        .order_by(JobInfo.c_time.desc(), JobInfo.u_time.desc())
        .offset(limit * (page - 1))
        .limit(limit)
        .all()
    )
    # 统计总数
    total = db.query(JobInfo).filter(*all_filters).count()

    if not res:
        return total, []
    return total, res


def add_deploy_task(
    db: Session,
    task: AutoDeployMqToHiveTask,
) -> bool:
    """添加部署任务."""
    db.add(task)
    db.commit()
    return True


def get_deploy_task_by_event_id(
    db: Session,
    event_id: int,
) -> Optional[AutoDeployMqToHiveTask]:
    """根据event_id获取部署任务."""
    res = (
        db.query(AutoDeployMqToHiveTask)
        .filter(AutoDeployMqToHiveTask.event_id == event_id)
        .first()
    )
    return res
