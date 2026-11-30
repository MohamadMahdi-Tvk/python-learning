# class & object

# برای ایجاد اشیاء یا ماهیت در زبان برنامه نویسی، از کلاس استفاده میشود
# مثلا میخواهیم ماهیتی برای کاربرانی ایجاد کنیم که در سایت فعالیت می کنند:
# حال برای این کلاس میتوانیم مجموعه رفتار ها و خصوصیات را مشخص کنیم

# ایجاد یک کلاس
# class User:
#     pass  # این کلمه کلیدی باعث میشود از این دستور رد شود


# نحوه استفاده از کلاسی که ساخته ایم:
# mohammad = User()
# print(type(mohammad))  # <class '__main__.User'>


# تعریف رفتار و خصوصیت برای کلاس خود:
# به متغییر هایی که داخل یک کلاس تعریف می شوند، خصوصیات آن کلاس می گویند
# class User:

#     # تعریف خصوصیت برای کلاس؛ به موارد پایین اتربیوت هم می گویند:
#     userName = "mohammad"
#     userFamily = "ordookhani"
#     userAge = 24

#     # تعریف فانکشن داخل کلاس؛ که یک رفتاری برای کلاس هست:
#     # self : بر می گرده به نمونه ای که از کلاس ایجاد کرده ایم
#     # بطور مثال سلف برمیگرده به متغییر محمد که در ادامه ایجاد کرده ایم
#     # بطور کلی بر میگرده به نمونه ای که از کلاس ایجاد کرده ایم
#     def showFullName(self):
#         return self.userName + self.userFamily

# یک نمونه ای از یوزر ایجاد می کنیم و داخل متغییر محمد ریختیم
# و وقتی اسم کلاس را می نویسیم و پرانتز باز و بسته قرار میدهیم
# میگیم یک کپی بگیر و بریز داخل متغییر محمد
# mohammad = User()
# بعد از نمونه سازی از کلاس، وقتی . رو بزنیم به اتربیوت های کلاس دسترسی داریم:
# print(mohammad.userName)  # mohammad
# mohammad.showFullName()

# ما از این کلاسی که ایجاد کرده ایم، میتونیم هرچند که خواستیم نمونه ایجاد کنیم
# و هر نمونه ای که بسازیم، از ساختار کلاس تبعیت می کند


# __init__(self):
# این یک فانکشن درون کلاس هایی هست که ایجاد می کنیم که میتوان مقادیر
# را وقتی از کلاس نمونه سازی می کنیم، تعیین کنیم؛ این فانکشن را ما فراخوانی نمی کنیم
# بلکه در لحظه ی نمونه سازی فراخوانی میشود،
# به اصطلاح بهش کانستراکتور یا اینیشیالایزر یا متد سازنده هم گفته میشود
# پس ساختار نهایی کلاس ما به این صورت می شود:
class User:
    userName = "mohamadmahdi"
    userFamily = "tavakoli"
    userAge = 30

    def showFullName(self):
        return f"{self.userName} {self.userFamily}"

    def __init__(self, userName, userFamily):
        self.userName = userName
        self.userFamily = userFamily


mohamamad = User("mohammad", "tavakoli")
alireza = User("alireza", "karimi")

print(mohamamad.showFullName())  # mohammad tavakoli
print(alireza.showFullName())  # alireza karimi

# --------------------------------------------------------------------------------------------------
# مثال: ایجاد یک کلاس برای اتوموبیل


class Car:
    def __init__(self, name, numberOfDoors, color):
        self.name = name
        # self.name => خودش یک خصوصیت نام برای ماهیت ماشین درنظر میگیرد
        self.numberOfDoors = numberOfDoors
        # self.numberOfDoors => خودش یک خصوصیت تعداد درب برای ماهیت ماشین درنظر میگیرد
        self.color = color
        # self.color => خودش یک خصوصیت رنگ برای ماهیت ماشین درنظر میگیرد
    
    def showCarFullInfo(self):
        return f"car name is {self.name} & car color is {self.color}"


# حالا نمونه سازی هایی برای ماشین های مختلف پیاده سازی می کنیم:
benz = Car("benz", 2, "red")
print(benz.color)  # red => با این روش به خصوصیت رنگ نمونه خود دسترسی داریم

lamborgini = Car("lamborgini", 2, "yellow")
print(lamborgini.color)  # yellow

# دسترسی به فانکشنی که برای کلاسمان ایجاد کرده ایم:
print(benz.showCarFullInfo()) # car name is benz & car color is red
print(lamborgini.showCarFullInfo()) # car name is lamborgini & car color is yellow