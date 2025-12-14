import os
import threading
import joblib

_lock = threading.Lock()
_cache = {}


def get_model(path):
    abs_path = os.path.abspath(path)
    with _lock:
        if abs_path in _cache:
            return _cache[abs_path]
        model = joblib.load(abs_path)
        _cache[abs_path] = model
        return model
