# یک مثال واقعی تر:
# دو تا کلاس لازم داریم؛ یکی برای قراردادهایی هست که باید بعدا پیاده سازی شوند
# و یک کلاس دیگر برای پیاده سازی آن قرار داد ها هست؛ پس هر کلاسی که از آی یوزرسرویس ارث بری کند
# موظف است که فانکشن های درون آن را پیاده سازی کند:

class IUserService:
    def getAllUsers(self): raise NotImplementedError
    def getUserById(self): raise NotImplementedError
    def createNewUser(self): raise NotImplementedError


class UserServiceBySql(IUserService):
    def getAllUsers(self):
        print("get all users from sql")

    def getUserById(self):
        print("get user by id from sql")

    def createNewUser(self):
        print("create new user from sql")


class UserServiceByOracle(IUserService):
    def getAllUsers(self):
        print("get all users from oracle")

    def getUserById(self):
        print("get user by id from oracle")

    def createNewUser(self):
        print("create new user from oracle")


userService = UserServiceBySql()
userService_by_oracle = UserServiceByOracle()

userService.getAllUsers()  # get all users from sql
userService.getUserById()  # get user by id from sql
userService.createNewUser()  # create new user from sql

userService_by_oracle.getAllUsers()  # get all users from oracle
userService_by_oracle.getUserById()  # get user by id from oracle
userService_by_oracle.createNewUser()  # create new user from oracle
