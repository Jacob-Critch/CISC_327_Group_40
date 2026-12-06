# Get base image
FROM python:3.14-alpine

# Set working directory
WORKDIR /inventory-management/

# Copy files
COPY . .

# Install dependencies
RUN pip install -r inventory-management/requirements.txt

# Run program
CMD ["python", "inventory-management/run.py"]
