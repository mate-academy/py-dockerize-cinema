FROM python:3.11-slim
LABEL maintainer="shkabura008@gmail.com"

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN adduser \
    --disabled-password \
    --no-create-home \
    my_user

RUN mkdir -p /files/media
RUN chown -R my_user /files/media
RUN chmod -R 755 /files/media

USER my_user
