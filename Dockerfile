FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /vol/web/media /vol/web/static \
    && adduser --disabled-password --no-create-home --gecos "" django-user \
    && chown -R django-user:django-user /vol/web

USER django-user

EXPOSE 8000
