FROM ubuntu:latest

WORKDIR /app

# Prevent timezone interaction
ENV DEBIAN_FRONTEND=noninteractive

# Install python + venv + pip
RUN apt-get update && \
    apt-get install -y python3 python3-pip python3-venv && \
    rm -rf /var/lib/apt/lists/*

# Create virtual environment
RUN python3 -m venv /venv

# Activate virtual environment
ENV PATH="/venv/bin:$PATH"

# Copy requirements first
COPY requirements.txt .

# Install packages inside venv
RUN pip install --no-cache-dir -r requirements.txt

# Copy rest of project
COPY . .

ENTRYPOINT ["python3"]
CMD ["manage.py", "runserver", "0.0.0.0:8000"]
