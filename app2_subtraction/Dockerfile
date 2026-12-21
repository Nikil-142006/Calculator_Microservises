FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY app2_subtraction/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY calculator ./calculator
COPY app2_subtraction ./app2_subtraction

RUN adduser --disabled-password --gecos "" appuser \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000
CMD ["python", "-m", "uvicorn", "app2_subtraction.main:app", "--host", "0.0.0.0", "--port", "8000"]
