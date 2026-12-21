FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY app5_main/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app5_main ./app5_main

RUN adduser --disabled-password --gecos "" appuser \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000
CMD ["python", "-m", "uvicorn", "app5_main.main:app", "--host", "0.0.0.0", "--port", "8000"]
