FROM python:3.12-slim

WORKDIR /app

# Install Python dependencies
COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

COPY tests/ ./tests/

# Copy database migration files
COPY db/ ./db/

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
