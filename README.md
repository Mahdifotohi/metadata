# 📂 Metadata Indexer with ExifTool & Elasticsearch

🇺🇸 **English**

A high-performance Python application that recursively scans files inside a directory, extracts metadata using **ExifTool**, and indexes the results into **Elasticsearch**.

The application is designed for processing large datasets by combining **Multiprocessing** and Elasticsearch's **Streaming Bulk API**, allowing millions of files to be indexed efficiently with low memory usage.

---

## ✨ Features

* Recursive file scanning
* Metadata extraction using ExifTool
* Elasticsearch indexing
* Multiprocessing support
* Streaming Bulk indexing
* Low memory consumption
* Error handling and logging
* Elasticsearch-compatible metadata normalization

---

## 🛠 Technologies

* Python 3
* Elasticsearch
* Docker & Docker Compose
* ExifTool
* Multiprocessing

---

## 📁 Project Structure

```text
.
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── data/
```

---

## ⚙️ Configuration

```python
ELASTIC_URL = "http://elasticsearch:9200"
INDEX_NAME = "exif_metadata"
ROOT_DIR = "/data/folder/"
BATCH_SIZE = 500
MAX_WORKERS = mp.cpu_count()
```

---

## 🚀 Running the Project

Build and start the containers:

```bash
docker compose up --build
```

or

```bash
docker compose up -d --build
```

---

## 🔍 Verify Elasticsearch

Open your browser:

```
http://localhost:9200
```

List all indices:

```
http://localhost:9200/_cat/indices?v
```

Search indexed documents:

```
http://localhost:9200/exif_metadata/_search?pretty
```

---

## 📄 Example Indexed Document

```json
{
  "file_path": "/data/folder/image.jpg",
  "status": "success",
  "file_name": "image.jpg",
  "size": 152345,
  "created_at": "2026-06-29T11:30:20",
  "modified_at": "2026-06-29T11:35:42",
  "metadata": {
    "File_FileType": "JPEG",
    "EXIF_ImageWidth": 4000,
    "EXIF_ImageHeight": 3000
  }
}
```

---

# 🇮🇷 نسخه فارسی

## معرفی

این پروژه یک برنامه پایتون برای **اسکن بازگشتی فایل‌ها**، استخراج متادیتا با استفاده از **ExifTool** و ذخیره اطلاعات در **Elasticsearch** است.

هدف پروژه، پردازش حجم بسیار زیادی از فایل‌ها با بیشترین سرعت و کمترین مصرف حافظه است. برای رسیدن به این هدف از **Multiprocessing** و **Streaming Bulk API** استفاده شده است.

---

## ✨ امکانات

* اسکن تمام فایل‌های یک پوشه و زیرپوشه‌ها
* استخراج متادیتای انواع فایل‌ها با ExifTool
* ذخیره اطلاعات در Elasticsearch
* استفاده از تمام هسته‌های پردازنده (Multiprocessing)
* ارسال اطلاعات به صورت Bulk
* مصرف بسیار کم حافظه
* ثبت فایل‌های موفق و ناموفق
* تبدیل نام فیلدهای متادیتا به فرمت سازگار با Elasticsearch

---

## 🛠 تکنولوژی‌ها

* Python 3
* Elasticsearch
* Docker
* Docker Compose
* ExifTool
* Multiprocessing

---

## 📁 ساختار پروژه

```text
.
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── data/
```

---

## ⚙️ تنظیمات

در فایل `main.py` می‌توانید تنظیمات زیر را تغییر دهید:

```python
ELASTIC_URL = "http://elasticsearch:9200"
INDEX_NAME = "exif_metadata"
ROOT_DIR = "/data/folder/"
BATCH_SIZE = 500
MAX_WORKERS = mp.cpu_count()
```

---

## 🚀 اجرای پروژه

برای ساخت و اجرای پروژه:

```bash
docker compose up --build
```

یا

```bash
docker compose up -d --build
```

---

## 🔍 بررسی Elasticsearch

پس از اجرای پروژه، در مرورگر آدرس‌های زیر را باز کنید:

صفحه اصلی Elasticsearch

```
http://localhost:9200
```

نمایش ایندکس‌ها

```
http://localhost:9200/_cat/indices?v
```

مشاهده اطلاعات ذخیره شده

```
http://localhost:9200/exif_metadata/_search?pretty
```

---

## 📄 نمونه داده ذخیره شده

```json
{
  "file_path": "/data/folder/image.jpg",
  "status": "success",
  "file_name": "image.jpg",
  "size": 152345,
  "created_at": "2026-06-29T11:30:20",
  "modified_at": "2026-06-29T11:35:42",
  "metadata": {
    "File_FileType": "JPEG",
    "EXIF_ImageWidth": 4000,
    "EXIF_ImageHeight": 3000
  }
}
```

---

## 📌 نحوه عملکرد

1. اتصال به Elasticsearch
2. اسکن بازگشتی تمام فایل‌های پوشه
3. استخراج متادیتا با ExifTool
4. جمع‌آوری اطلاعات فایل (نام، مسیر، حجم و زمان‌ها)
5. نرمال‌سازی نام فیلدهای متادیتا
6. ارسال اطلاعات به Elasticsearch به صورت Bulk
7. ثبت خطاهای احتمالی بدون توقف برنامه

---

## 📜 License

This project is released for educational and research purposes.

این پروژه صرفاً با اهداف آموزشی و تحقیقاتی منتشر شده است.
