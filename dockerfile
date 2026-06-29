FROM python:3.11-slim

WORKDIR /app

# نصب exiftool
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libimage-exiftool-perl \
        perl \
    && rm -rf /var/lib/apt/lists/*

# تست نصب (اگر نصب نشه build fail میشه)
RUN exiftool -ver

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY exif_metadata.py .

CMD ["python", "exif_metadata.py"]