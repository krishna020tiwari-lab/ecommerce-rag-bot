FROM python:3.11-slim

WORKDIR /app

# Install dependencies first (cached for faster rebuilds)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your project code and policy data
COPY . .

# Build the ChromaDB index inside the container
RUN python ingest.py

# Hugging Face Spaces expects port 7860
EXPOSE 7860
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]