FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml README.md /app/
COPY agent /app/agent
COPY products.yaml /app/products.yaml

RUN uv pip install --system .

ENTRYPOINT ["pulse"]
CMD ["--help"]
