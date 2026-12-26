# ===== STAGE 1: BUILDER =====

# Pin by digest for reproducible builds: python:3.12-slim@sha256:<digest>
ARG PYTHON_IMAGE=python:3.12-slim

FROM ${PYTHON_IMAGE} AS builder

ENV VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /build

# Isolated Python environment
RUN python -m venv /opt/venv

# Dependencies are copied before source to use layer caching
COPY app1_addition/requirements.lock ./requirements.lock
RUN pip install --no-cache-dir --require-hashes -r requirements.lock

# pip is not needed at runtime
RUN pip uninstall -y pip

COPY calculator/ ./calculator/
COPY app1_addition/ ./app1_addition/

# Compile to bytecode, remove source, set read-only permissions.
# -s and -p make tracebacks show /app paths instead of /build.
RUN python -m compileall -b -q -s /build -p /app \
    /build/calculator /build/app1_addition && \
    find /build/calculator /build/app1_addition \
    -type f -name '*.py' -delete && \
    find /build/calculator /build/app1_addition \
    -type d -name '__pycache__' -prune -exec rm -rf {} + && \
    chmod -R a=rX /build/calculator /build/app1_addition


# ===== STAGE 2: RUNTIME =====
FROM ${PYTHON_IMAGE} AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONFAULTHANDLER=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    HOME=/tmp \
    TMPDIR=/tmp \
    XDG_CACHE_HOME=/tmp/.cache

WORKDIR /app
# Hide the base image's pip (does not reduce image size)
RUN /usr/local/bin/python -m pip uninstall -y pip

# Restricted system user and group
RUN groupadd --system --gid 10001 nikhil && \
    useradd --system --uid 10001 --gid 10001 \
    --no-create-home --shell /usr/sbin/nologin nikhil
# Installed dependencies only
COPY --from=builder /opt/venv /opt/venv
# Compiled app, owned by root so the app cannot modify it
COPY --from=builder --chown=root:root /build/calculator ./calculator
COPY --from=builder --chown=root:root /build/app1_addition ./app1_addition
# Run as non-root
USER 10001:10001
EXPOSE 8000

STOPSIGNAL SIGTERM
# Used by Docker and Compose; Kubernetes needs its own probes
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1
# Exec form, so Uvicorn receives signals directly
CMD ["uvicorn", "app1_addition.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]