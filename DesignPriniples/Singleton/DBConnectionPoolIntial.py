
class DBConnectionPool:

    def __init__(self,url,user,password,max_pool_size):
        self.url = url
        self.user = user
        self.password = password
        self.max_pool_size = max_pool_size
        self.pool = []

    