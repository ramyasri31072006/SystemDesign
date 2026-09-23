from DBConnectionDoubleLock import DBConnection 

instance1 = DBConnection("url1", "user1", "password1")
instance2 = DBConnection("url2", "user2", "password2")
print(instance1 is instance2)  # True, both variables point to the same instance of DBConnection due 
#to the singleton pattern implemented in the class