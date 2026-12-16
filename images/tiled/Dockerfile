FROM ghcr.io/astral-sh/uv:python3.12-bookworm

WORKDIR /app

COPY requirements.txt /app/requirements.txt

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
ENV UV_NO_DEV=1
ENV UV_TOOL_BIN_DIR=/usr/local/bin
ENV PYTHONUNBUFFERED=1
ENV UV_CACHE_DIR=/tmp/uv-cache
ENV UV_NO_SYNC=1
ENV UV_FROZEN=1

RUN uv venv

RUN uv pip install -r requirements.txt

COPY . /app

ENV PATH=/app/.venv/bin:$PATH

ENTRYPOINT []