FROM python:3.10-alpine

ENV PYTHONDONTWRITEBYTECODE=1
ENV PUTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN adduser --disabled-password --no-create-home django-user \
    && mkdir -p /vol/web/media /vol/web/static \
    && chown -R django-user /vol/web

USER django-user
