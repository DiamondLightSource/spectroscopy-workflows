FROM docker.io/library/python:3.12-bookworm

WORKDIR /app


COPY requirements.txt /app/requirements.txt

RUN python -m venv /app/venv

RUN /app/venv/bin/pip install --no-cache-dir -r requirements.txt

COPY . /app/

ENV PATH="/app/venv/$PATH"

CMD ["python", "test.py"]