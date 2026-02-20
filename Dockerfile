FROM python:3.11-slim

WORKDIR /app

# System deps for Ray Data (pyarrow) and build tools
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (better caching)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

#disabling gpu future warning when using ray
ENV RAY_ACCEL_ENV_VAR_OVERRIDE_ON_ZERO=0

#no longer baking in code into image but doing it at runtime instead
# Copy the rest of the project files
# COPY . .

#build command
#docker build -t ray-dev .