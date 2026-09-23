from DBConnectionPoolIntial import DBConnectionPool 

db_pool1= DBConnectionPool("jdbc:mysql://localhost:3306/mydb", "username", "password", 10)
db_pool2= DBConnectionPool(url ="jdbc:mysql://localhost:3306/mydb", user="username", password="password", max_pool_size=10)

print(db_pool1 is db_pool2)  # This will print False, as they are two different instances of DBConnectionPool