from pydantic import BaseModel


class CommonResponseSchema(BaseModel):
    code: int = 0
    msg: str = "success"


class CommonResponseDataSchema(BaseModel):
    code: int = 0
    msg: str = "success"
    data: list = []
