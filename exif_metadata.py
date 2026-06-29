import os
import time
from datetime import datetime
from elasticsearch import Elasticsearch, helpers
import multiprocessing as mp
from exiftool import ExifToolHelper
import hashlib

# ------------------ CONFIG ------------------
ELASTIC_URL = "http://elasticsearch:9200"
INDEX_NAME = "exif_metadata"
ROOT_DIR = "/data/folder/"
BATCH_SIZE = 500
MAX_WORKERS = mp.cpu_count()

# ------------------ ELASTIC ------------------
def get_es():
    while True:
        try:
            es = Elasticsearch(
                ELASTIC_URL,
                request_timeout=120,
                retry_on_timeout=True,
                max_retries=5,
            )
            es.info()
            print("✅ Elasticsearch is ready")
            return es
        except Exception as e:
            print(f"⏳ Waiting for Elasticsearch... ({e})")
            time.sleep(5)

def iso_time(ts):
    return datetime.fromtimestamp(ts).isoformat()

# ------------------ Worker ------------------
_exif = None

def init_worker():
    global _exif
    _exif = ExifToolHelper()

def normalize_metadata(meta):
    return {k.replace(":", "_").replace(".", "_"): v for k, v in meta.items()}

def build_doc(path):
    global _exif
    try:
        raw_meta = _exif.get_metadata(path)[0]
        stat = os.stat(path)
        file_id = hashlib.sha256(path.encode()).hexdigest()

        return {
            "_index": INDEX_NAME,
            "_id": file_id,
            "_source": {
                "file_path": path,
                "status": "success",
                "file_name": os.path.basename(path),
                "size": stat.st_size,
                "created_at": iso_time(stat.st_ctime),
                "modified_at": iso_time(stat.st_mtime),
                "metadata": normalize_metadata(raw_meta),
            },
        }
    except Exception as e:
        return {
            "_index": INDEX_NAME,
            "_source": {
                "file_path": path,
                "error_type": type(e).__name__,
                "status":"error",
                "error_message": str(e),
            }
        }

# ------------------ Main ------------------
def run():
    es = get_es()

    files = (
        os.path.join(r, f)
        for r, _, fs in os.walk(ROOT_DIR)
        for f in fs
    )

    with mp.Pool(MAX_WORKERS, initializer=init_worker) as pool:
        docs = pool.imap_unordered(build_doc, files, chunksize=200)

        success = 0
        failed = 0

        for ok, _ in helpers.streaming_bulk(
            es,
            docs,
            chunk_size=BATCH_SIZE,
            max_retries=3,
            raise_on_error=False,
        ):
            success += int(ok)
            failed += int(not ok)

    print("Success:", success)
    print("Failed:", failed)

if __name__ == "__main__":
    run()
