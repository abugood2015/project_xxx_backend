#! /usr/bin/env python
# -*- coding: UTF-8 -*-
"""配置模块."""


class Config(object):
    class Wechat:
        """wechat机器人配置."""

        WEB_HOOK_URL = ""

    class LOG:
        """日志配置."""

        LOG_DIR = '/data/logs/python/xxx_backend'

    class MySQL:
        """数据库配置."""

        # 线上环境 xxx集群 xxx_yy库
        HOST_xxx = "xxx-xxx-rw.db.xxx.inner"
        PORT_xxx = 6321
        USER_xxx = "xxx_yy_rw"
        PASSWD_xxx = ""
        DB_xxx = "xxx_yy"
        xxx_YY_DB_URL = f"mysql+pymysql://{USER_xxx}:{PASSWD_xxx}@{HOST_xxx}:{PORT_xxx}/{DB_xxx}"

        # :::::::::::::::::::::::: 测试环境 ::::::::::::::::::::::::
        TEST_HOST = ""
        TEST_PORT = 3307
        TEST_USER = "xxx"
        TEST_PASSWD = ""
        TEST_DB_xxx_YY = "xxx_test"
        TEST_DB_URL_xxx_YY = f"mysql+pymysql://{TEST_USER}:{TEST_PASSWD}@{TEST_HOST}:{TEST_PORT}/{TEST_DB_xxx_YY}"
