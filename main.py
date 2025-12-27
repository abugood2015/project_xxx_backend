#! /usr/bin/env python
# -*- coding: UTF-8 -*-
import os

from fastapi import FastAPI
import uvicorn
from fastapi.exceptions import RequestValidationError
from starlette.middleware.cors import CORSMiddleware

from conf.config import Config
from router import common_router, source_router, job_router
from utils.log_handle import uvicorn_log_config

app = FastAPI()

app.include_router(common_router.router)
app.include_router(job_router.router)
app.include_router(source_router.router)

# 允许所有域名的请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/ping")
def ping():
    return "pong"


# 请求参数校验异常处理
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return {
        "code": 3001,
        "msg": str(exc),
    }


def main():
    if not os.path.exists(Config.LOG.LOG_DIR):
        os.makedirs(Config.LOG.LOG_DIR)

    uvicorn.run(
        app="main:app",
        host="0.0.0.0",
        port=80,
        log_config=uvicorn_log_config,
        reload=True,
    )


if __name__ == "__main__":
    main()
