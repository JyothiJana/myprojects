from datetime import datetime
import threading

url_store = {}
lock = threading.Lock()

def save_url(short_code, original_url):
    with lock:
        url_store[short_code] = {
            "url": original_url,
            "created_at": datetime.utcnow().isoformat(),
            "clicks": 0
        }

def get_url(short_code):
    return url_store.get(short_code)

def increment_clicks(short_code):
    with lock:
        if short_code in url_store:
            url_store[short_code]['clicks'] += 1
