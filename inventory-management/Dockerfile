# Installs the latest Node.js
FROM node:latest

# Get base image
FROM python:3.14-alpine

# Set working directory
WORKDIR /

# Copy files
COPY . .

# Install dependencies
RUN pip install -r requirements.txt

# Run program
CMD ["python", "run.py"]
