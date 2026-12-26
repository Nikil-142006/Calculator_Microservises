FROM python:3.12-slim AS builder

WORKDIR /build

COPY app3_multiplication/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY --from=builder /install/ /usr/local/

# Create a non-root user.
RUN useradd --system --uid 10001 --user-group \
    --create-home --shell /usr/sbin/nologin nikhil

# Keep application files read-only for the runtime user.
COPY --chown=root:root calculator ./calculator
COPY --chown=root:root app3_multiplication ./app3_multiplication
RUN chmod -R a=rX /app

USER 10001:10001

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1

CMD ["uvicorn", "app3_multiplication.main:app", "--host", "0.0.0.0", "--port", "8000"]
