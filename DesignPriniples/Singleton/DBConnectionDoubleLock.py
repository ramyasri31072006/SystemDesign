import threading
class DBConnection:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, url, user, password):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
