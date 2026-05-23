FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

COPY . .

# VERY IMPORTANT
ENV PYTHONPATH=/app:/app/backend

RUN pip install --no-cache-dir -r backend/requirements.txt
RUN pip install --no-cache-dir -r frontend/requirements.txt

EXPOSE 8000 8501

CMD ["sh", "-c", "cd backend && uvicorn main:app --host 0.0.0.0 --port 8000 & cd /app && streamlit run frontend/ui.py --server.address=0.0.0.0 --server.port=8501"]