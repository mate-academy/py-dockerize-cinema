FROM python:3.14-slim
LABEL maintainer="goncharov.kostiantyn@gmail.com"

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /files/media
RUN useradd --no-create-home appuser
RUN chown -R appuser:appuser /files/media
USER appuser

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
