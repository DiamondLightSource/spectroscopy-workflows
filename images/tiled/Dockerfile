FROM ghcr.io/astral-sh/uv:python3.12-bookworm

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
ENV UV_NO_DEV=1
ENV UV_TOOL_BIN_DIR=/usr/local/bin
ENV PYTHONUNBUFFERED=1

RUN uv venv

RUN uv pip install papermill ipython ipykernel nbconvert jupyter tiled[client]

COPY . /app

RUN --mount=type=cache,target=/root/.cache/uv

ENV PATH=/app/.venv/bin:$PATH

ENTRYPOINT []