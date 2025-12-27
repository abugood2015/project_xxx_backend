FROM python:3.8-bullseye

ENV TZ=Asia/Shanghai

WORKDIR /code/service
COPY . .

RUN pip install --upgrade pip

RUN pip install poetry \
    && poetry install

ENTRYPOINT ["poetry", "run","python", "main.py"]
