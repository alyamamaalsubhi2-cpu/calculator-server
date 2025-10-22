# Use official Python 3.12 image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy Python files
COPY Fastapi_Calculator.py .
COPY requirements.txt .

# Install dependencies
RUN pip install  -r requirements.txt


# Run the app
CMD ["uvicorn", "Fastapi_Calculator:application", "--host", "0.0.0.0", "--port", "8000"]
