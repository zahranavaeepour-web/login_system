import random
from notification import send_sms
def security_decorator(func):
    def wrapper(*args,**kwargs):
        print("This is authentication process...")
        user = func(*args,**kwargs)
        if user is not None :
            rand = random.randrange(10000,100000)
            send_sms(rand,user.phone)
            code = int(input("Enter security code : "))
            if rand == code :
                print(f"Wellcome Dear {user.username}")
            else :
                print("Wrong code!!!")
    return wrapper
class User:
    users_list = list()
    def __init__(self,username,password,phone):
        self.username = username
        self.password = password
        self.phone = phone
        self.users_list.append(self)

    @security_decorator
    def loggin(name,pas):
        for u in User.users_list :
            if u.username == name :
                if u.password == pas :
                    return u
        print("Invalid username or password!")
        return None            


user1 =  User("Reza","123","09112322212")       
user2 = User("Negar","432","09119090064")
user3 = User("Panah","876p","09218777111")

name = input("Enter username : ")
password = input("Enter password : ")
User.loggin(name,password)
        
    
