from DBConnectionLazyLoading import DBConnection as DBConnectionLazy
from DBConnectionEagerLoading import DBConnection as DBConnectionEager

DBConnection1 = DBConnectionLazy("url1", "user1", "password1")
DBConnection2 = DBConnectionLazy("url2", "user2", "password2")
DBConnection3 = DBConnectionEager("url3", "user3", "password3")
DBConnection4 = DBConnectionEager("url4", "user4", "password4")
print(DBConnection1 is DBConnection2)  # True, both variables point to the same instance of
                                       # DBConnection due to the singleton pattern implemented in the class
print(DBConnection3 is DBConnection4)  # True, both variables point to the same instance of