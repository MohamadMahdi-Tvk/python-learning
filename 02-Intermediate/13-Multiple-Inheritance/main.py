# پایتون جزو زبان هایی هست که از وراثت چندگانه پشتیبانی می کند؛ به این معنی که می توان در آن واحد، یک کلاس داشته
# باشیم که از چندین کلاس مختلف ارث بری کرده باشد

# کلاس های زیر را درنظر بگیرید:
class Person:
    def __init__(self, name):
        print("Person Init")
        self.name = name

    def sayHello(self):
        return f"hello {self.name} in Person Class"

    def sayBye(self):
        return f"goodbye {self.name}"


class User:
    def __init__(self, name):
        print("User Init")
        self.name = name

    def sayHello(self):
        return f"hello {self.name} in User Class"

# در این کلاس، هم از کلاس پرسن و هم از کلاس یوزر ارث بری کرده ایم:
class Admin(Person, User):
    def __init__(self, name):
        print("Admin Init")
        super().__init__(name)

person_1 = Admin('mohamadmahdi')
# Admin Init
# Person Init
# اما یک مساله ای وجود دارد؛ ما در دو کلاس والد، یک فانکشن یکسان سیهلو رو داریم، کدام باید اجرا شود؟
print(person_1.sayHello()) # hello mohamadmahdi in Person Class
print(person_1.sayBye()) # goodbye mohamadmahdi

# isinstance:
# این دستور کارش اینه که میاد چک می کنه آیا آبجکتی که ما داریم نمونه ای از کلاسی که بهش پاس میدیم هست یا خیر:
print(isinstance(person_1, Admin)) # True
print(isinstance(person_1, User)) # True
print(isinstance(person_1, Person)) # True
# پس یوزر_1 همزمان یک نمونه ای از کلاس های ادمین، یوزر و پرسن هست، یعنی ما وراثت چندگانه رو پیاده سازی کرده ایم

# ترتیب وراثت:
# ما وقتی در کلاس فرزند، از سوپر استفاده می کنیم، کلاس سوپر، میره سراغ اولین کلاسی که بهش داخل پرانتز پاس داده ایم
# که در اینجا کلاس والد پرسن هست، پس میره اول دستورات آن را اجرا می کند

# حال اگر بخواهیم هردو اینیت اجرا شوند، باید بصورت دستی آن را اضافه کنیم و دیگه از سوپر استفاده نکنیم؛ یعنی:
# class Admin(Person, User):
#     def __init__(self, name):
#         print("Admin Init")
#         User.__init__(self, name)
#         Person.__init__(self, name)
# حالا، یک مساله دیگری مطرح است؛ ما در یوزر و پرسن توی جفتشون داریم نام را دریافت می کنیم؛ اینجا یکی از کاربردهای
# نیم منگلینگ مطرح می شود که دو تا آندرلاین قرار می دهیم؛ و ساختار کلاس های ما به این شکل می شود:
# class Person:
#     def __init__(self, name):
#         print("Person Init")
#         self.__name = name

#     def sayHello(self):
#         return f"hello {self._Person__name} in Person Class"

#     def sayBye(self):
#         return f"goodbye {self._Person__name}"
        
# class User:
#     def __init__(self, name):
#         print("User Init")
#         self.__name = name

#     def sayHello(self):
#         return f"hello {self._User__name} in User Class"

# class Admin(Person, User):
#     def __init__(self, name):
#         print("Admin Init")
#         print(f'got name is {name}')
#         User.__init__(self, 'user name')  
#         Person.__init__(self, 'person name')

# person_1 = Admin('mohammad')
# Admin Init
# got name is mohammad
# User Init
# Person Init
# print(person_1._Person__name) # person name
# print(person_1._User__name) # user name

# ولی بطور کلی، ارث بری چندگانه آنقدری استفاده ندارد