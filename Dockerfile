# image that already has Python
FROM python:3.12-slim

# Create app directory
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project code
COPY . .

CMD ["python", "classifier.py"]