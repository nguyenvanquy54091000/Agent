# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .
# Create a non-root user for security (optional but recommended)
# We stay as root for now to avoid permission issues with the SQLite DB for simpler setup
# USER autogenuser 

# Expose the port Gradio is running on
EXPOSE 8090

# Command to run the application
CMD ["python", "app.py"]
