class DBConnection:
    _instance = None

    def __new__(cls, url, user, password):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, url, user, password):
        if hasattr(self, "_initialized"):
            return

        self.url = url
        self.user = user
        self.password = password

        # Create DB connection here

        self._initialized = True