FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential python3-dev && rm -rf /var/lib/apt/lists/*

RUN python -m venv $VIRTUAL_ENV
WORKDIR /workspace

COPY requirements.txt /tmp/requirements.txt
RUN pip install -U pip && (pip install -r /tmp/requirements.txt || true)
