class DBConnection:
    _instance = None
    def __new__(cls,url,user,password):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Lazy initialization:
# The singleton instance is created only when
# DBConnectionSingleThread() is called for the first time.
# works in single-threaded environments, but not in multi-threaded environments
# Bcoz it doesn't ensure thread safety.
#can be implemented using double-checked locking or other synchronization mechanisms
# to ensure that only one instance is created even in multi-threaded environments.