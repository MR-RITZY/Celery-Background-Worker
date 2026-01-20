FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY requirements.txt .

RUN uv pip install --system --no-cache-dir -r requirements.txt

COPY . .

CMD ["celery", "-A",  "src.background_worker.celery_task:app", "worker", "--loglevel=info", "--concurrency=5"]