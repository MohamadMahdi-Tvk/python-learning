# Class Methods
# برای زمانی که بخواهیم یک متدی فقط برای خود کلاس باشد
# و نیازی نباشد یک نمونه ای از آن کلاس ایجاد شود
# برای پیاده سازی آن، نیاز هست از دکوریتور کلاس متد استفاده کنیم
# داخل پرانتز دیگر سلف ارسال نمیشود، بلکه خود کلاس ارسال می شود

class User:
    activeUsers = 0
    
    def __init__(self, name, family):
        self.name = name
        self.family = family
        User.activeUsers += 1
        print(f"{self.name} logged in")
    
    def logOut(self):
        User.activeUsers -= 1
        print(f"{self.name} has logged out")
        
    # ایجاد یک کلاس متد:
    @classmethod
    def getActiveUsersCount(cls):
        # print(cls) # <class '__main__.User'> => اگر خود کلاس را پرینت کنیم
        print(f"there are currently {cls.activeUsers} active users")
        
    # یک کلاس متد، برای زمانی که یک نام و نام خانوادگی از طریق خود کلاس به متد ارسال کنیم
    # و سپس خودش میاد رشته ها را جدا می کند، سپس یک نمونه از یوزر در قسمت ریترن یوزر می سازد و بر میگرداند
    @classmethod
    def from_string(User, string_data):
        # روش اول:
        # data = string_data.split(',')
        # return User(data[0], data[1])
        
        # روش دوم:
        name, family = string_data.split(',')
        return User(name, family)
        # return User(name, family) => در این خط یک نمونه ای از کلاسمان ساخته می شود
        # نکته درمورد ورودی اول برای کلاس متد:
        # مهم نیست نام ورودی اول برای کلاس متد چه چیزی باشد، میتوان سی ال اس قرار داد
        # یا نام خود کلاس، به هرحال چون از دکوریتور کلاس متد برای آن استفاده کرده ایم
        # خودش هر اسمی در ورودی اول قرار دهیم، به عنوان کلاس جاری درنظر می گیرد
        

User.getActiveUsersCount() # there are currently 0 active users
me = User('mohamadmahdi', 'tavakoli') # mohamadmahdi logged in
you = User("alireza", "karimi") # alireza logged in
User.getActiveUsersCount() # there are currently 2 active users
# البته از طریق نمونه هم به آن دسترسی داریم:
# me.getActiveUsersCount() # there are currently 2 active users

# این مورد را در فانکشن فرامکیز در دیکشنری ها دیده بودیم:
# print(dict.fromkeys([1, 2, 3], 'hello'))

# شبیه فانکشن فرامکیز، یک فانکشن هم برای کلاس خودمان ایجاد کردیم
# به اسم فرام استرینگ:
newInstance = User.from_string("mohammad,ordookhani")
print(newInstance.name, newInstance.family)
