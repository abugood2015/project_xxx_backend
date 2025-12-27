#! /usr/bin/env python
# -*- coding: UTF-8 -*-
# sqlacodegen --outfile db/db_model2.py mysql+pymysql://user:user@127.0.0.1:3306/xxx_test
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.db_model import Base

from conf.config import Config

SQLALCHEMY_DATABASE_URL = Config.MySQL.xxx_YY_DB_URL

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    echo=False,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
