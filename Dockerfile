FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /files/media /files/static \
    && adduser --disabled-password --no-create-home django-user \
    && chown -R django-user /files \
    && chmod -R 755 /files

USER django-user
