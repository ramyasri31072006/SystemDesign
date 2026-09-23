class DBConnection:
    _instance = None
    def __new__(cls,url,user,password):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
instance = DBConnection("url","user","password")
# Eager initialization:
# The singleton instance is created immediately when the module is loaded
# and this line is executed, rather than waiting until it is first needed.
# Disadvantages of eager initialization:
# 1. The object is created even if it is never used.
# 2. It consumes memory and resources unnecessarily.
# 3. Application startup may become slower if object creation is expensive.
#Works in Multi-threaded environments, but it may not be suitable for all use cases, 
# especially if the object creation is expensive or if the object is not always needed.
